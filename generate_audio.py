#!/usr/bin/env python3
"""
Hola西語（spanish-app）歐西音檔批次產生器
- 自動掃描 data/lesson*.json（支援自然排序，如 lesson1, lesson2, ..., lesson10）
- 使用西班牙本土（es-ES）神經網路男女聲線
- 同步產出正常語速（{id}.mp3）與烏龜慢速（{id}_slow.mp3，-30%）
- 內建冪等機制：已存在的 MP3 會自動略過，可隨時新增課數後重跑

安裝依賴：
    pip install edge-tts

使用方式：
    python generate_audio.py                     # 自動掃描 data/lesson*.json
    python generate_audio.py data/lesson2.json   # 只處理指定課別
    python generate_audio.py --force             # 強制重新生成所有音檔
"""

import argparse
import asyncio
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

try:
    import edge_tts
except ImportError:
    print("❌ 找不到 edge-tts 套件，請先在終端機執行：pip install edge-tts")
    sys.exit(1)

# 西班牙本土（歐西 es-ES）神經網路語音設定
VOICES = {
    "male": "es-ES-AlvaroNeural",
    "female": "es-ES-ElviraNeural",
}

DEFAULT_DATA_DIR = Path("data")
DEFAULT_AUDIO_DIR = Path("audio")
DEFAULT_VOLUME = "+50%"


def natural_sort_key(path: Path):
    """自然排序：確保 lesson2.json 排在 lesson10.json 前面。"""
    return [
        int(part) if part.isdigit() else part.lower()
        for part in re.split(r"(\d+)", path.name)
    ]


def discover_lesson_files(explicit_files: list[str], data_dir: Path) -> list[Path]:
    """收集要處理的題庫 JSON 檔案清單。"""
    if explicit_files:
        files = [Path(f) for f in explicit_files]
    else:
        files = sorted(data_dir.glob("lesson*.json"), key=natural_sort_key)
        # 若根目錄剛好也有 lesson*.json 且 data/ 內為空，做相容處理
        if not files:
            files = sorted(Path(".").glob("lesson*.json"), key=natural_sort_key)
    return files


def apply_limiter_boost(mp3_path: Path) -> None:
    """若系統裝有 ffmpeg，補足聽感響度並加上防爆音限制器（峰值 <= -0.9 dBFS）。"""
    if not shutil.which("ffmpeg"):
        return
    tmp_path = mp3_path.with_suffix(".boost.mp3")
    subprocess.run(
        [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(mp3_path),
            "-af", "volume=2.0dB,alimiter=limit=0.91:attack=5:release=50:level=false",
            "-ar", "24000", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "64k",
            str(tmp_path),
        ],
        check=True,
    )
    tmp_path.replace(mp3_path)


async def generate_one(
    text: str,
    voice: str,
    output_path: Path,
    rate: str = "+0%",
    volume: str = DEFAULT_VOLUME,
    force: bool = False,
) -> str:
    """產出單一 MP3 音檔（預設放大 50% 音量＋防破音保護），回傳狀態：created / skipped / failed。"""
    if output_path.exists() and not force:
        return "skipped"

    try:
        communicate = edge_tts.Communicate(
            text=text, voice=voice, rate=rate, volume=volume
        )
        await communicate.save(str(output_path))
        apply_limiter_boost(output_path)
        print(f"  ✅ 已產生：{output_path.name} ({voice}, rate={rate}, volume={volume})")
        return "created"
    except Exception as exc:
        print(f"  ❌ 產生失敗：{output_path.name} -> {exc}")
        return "failed"


async def process_lesson_file(
    lesson_path: Path, audio_dir: Path, force: bool = False
) -> dict[str, int]:
    """讀取單一課別 JSON 並產出所有句子的正常速與慢速音檔。"""
    stats = {"created": 0, "skipped": 0, "failed": 0}

    if not lesson_path.exists():
        print(f"⚠️ 找不到檔案：{lesson_path}")
        return stats

    with lesson_path.open("r", encoding="utf-8") as f:
        lesson = json.load(f)

    lesson_title = lesson.get("title", lesson_path.name)
    print(f"\n📘 處理課別：{lesson_title} ({lesson_path})")

    for unit in lesson.get("units", []):
        unit_title = unit.get("title", unit.get("unit_id", ""))
        print(f"  📂 關卡：{unit_title}")
        for item in unit.get("dialogues", []):
            base_id = item["id"]
            text = item["es"]
            voice = VOICES.get(item.get("speaker", "female"), VOICES["female"])

            # 1. 正常語速
            res_normal = await generate_one(
                text=text,
                voice=voice,
                output_path=audio_dir / f"{base_id}.mp3",
                rate="+0%",
                force=force,
            )
            stats[res_normal] += 1

            # 2. 烏龜慢速（於生成階段降速 30%，維持彈舌音與咬舌音清晰度）
            res_slow = await generate_one(
                text=text,
                voice=voice,
                output_path=audio_dir / f"{base_id}_slow.mp3",
                rate="-30%",
                force=force,
            )
            stats[res_slow] += 1

    return stats


async def main():
    parser = argparse.ArgumentParser(
        description="自動掃描 data/lesson*.json 並產出西班牙本土（es-ES）雙速 MP3 音檔"
    )
    parser.add_argument(
        "files",
        nargs="*",
        help="可選：指定單一或多個 JSON 檔案路徑；留空則自動掃描 data/lesson*.json",
    )
    parser.add_argument(
        "--data-dir",
        default=str(DEFAULT_DATA_DIR),
        help="題庫資料夾路徑（預設：data）",
    )
    parser.add_argument(
        "--audio-dir",
        default=str(DEFAULT_AUDIO_DIR),
        help="音檔輸出資料夾路徑（預設：audio）",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="強制覆寫已存在的 MP3 檔案",
    )
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    audio_dir = Path(args.audio_dir)
    audio_dir.mkdir(parents=True, exist_ok=True)

    lesson_files = discover_lesson_files(args.files, data_dir)
    if not lesson_files:
        print(f"⚠️ 在 {data_dir}/ 找不到任何 lesson*.json 題庫檔。")
        sys.exit(1)

    print(f"🔍 共掃描到 {len(lesson_files)} 份題庫：{[p.name for p in lesson_files]}")

    total = {"created": 0, "skipped": 0, "failed": 0}
    for lesson_path in lesson_files:
        res = await process_lesson_file(lesson_path, audio_dir, force=args.force)
        for k in total:
            total[k] += res[k]

    print("\n" + "=" * 48)
    print(
        f"🎉 執行完成！新產生：{total['created']} 個｜"
        f"略過已存在：{total['skipped']} 個｜失敗：{total['failed']} 個"
    )
    print(f"📁 音檔位置：{audio_dir.resolve()}")


if __name__ == "__main__":
    asyncio.run(main())
