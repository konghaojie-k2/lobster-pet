#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Nanobot + Lobster Pet 集成安装脚本
自动完成以下工作:
1. 创建 Python 虚拟环境
2. 安装 nanobot 及依赖
3. 初始化 nanobot 配置
4. 启用 webhook channel
"""

import json
import os
import subprocess
import sys
from pathlib import Path

# 项目根目录
PROJECT_ROOT = Path(__file__).parent.resolve()
VENDOR_DIR = PROJECT_ROOT / "vendor"
NANOBOT_DIR = VENDOR_DIR / "nanobot"
VENV_DIR = VENDOR_DIR / ".venv"
CONFIG_DIR = VENDOR_DIR / ".nanobot"
CONFIG_FILE = CONFIG_DIR / "config.json"
WEBHOOK_PORT = 9000


def run_command(cmd, cwd=None, check=True):
    """运行命令并返回结果"""
    print(f"[CMD] {' '.join(str(c) for c in cmd)}")
    result = subprocess.run(cmd, cwd=cwd, shell=True)
    if check and result.returncode != 0:
        print(f"[ERROR] 命令执行失败，退出码: {result.returncode}")
        sys.exit(1)
    return result


def check_uv():
    """检查 uv 是否安装"""
    try:
        result = subprocess.run(["uv", "--version"], capture_output=True, text=True)
        print(f"[OK] uv 已安装: {result.stdout.strip()}")
        return True
    except FileNotFoundError:
        print("[INFO] uv 未安装，正在安装...")
        return False


def install_uv():
    """安装 uv"""
    print("[INFO] 安装 uv...")
    if sys.platform == "win32":
        # Windows
        result = subprocess.run(
            ["powershell", "-ExecutionPolicy", "ByPass", "-c",
             "irm https://astral.sh/uv/install.ps1 | iex"],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            print("[ERROR] uv 安装失败")
            print(result.stderr)
            sys.exit(1)
        # 添加到 PATH
        uv_path = Path.home() / ".cargo" / "bin"
        os.environ["PATH"] = str(uv_path) + os.pathsep + os.environ.get("PATH", "")
    else:
        # Unix
        result = subprocess.run(
            ["curl", "-LsSf", "https://astral.sh/uv/install.sh"],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            print("[ERROR] uv 安装脚本下载失败")
            sys.exit(1)
        subprocess.run(["sh"], input=result.stdout, text=True)


def create_venv():
    """创建虚拟环境"""
    if VENV_DIR.exists():
        print(f"[INFO] 虚拟环境已存在: {VENV_DIR}")
        return

    print(f"[INFO] 创建虚拟环境: {VENV_DIR}")
    run_command(["uv", "venv", str(VENV_DIR)])


def install_nanobot():
    """安装 nanobot 和依赖"""
    print("[INFO] 安装 nanobot 及依赖...")

    # 使用 uv 安装 nanobot
    # 首先安装 nanobot 包(它包含 nanobot.channels.webhook)
    run_command([
        "uv", "pip", "install",
        "--python", str(VENV_DIR / "Scripts" / "python.exe"),
        "-e", str(NANOBOT_DIR),
        "--no-deps"
    ])

    # 安装 nanobot 的依赖
    # 读取 pyproject.toml 获取依赖
    pyproject = NANOBOT_DIR / "pyproject.toml"
    if pyproject.exists():
        # 使用 uv sync 从 lock 文件安装
        try:
            run_command([
                "uv", "sync",
                "--python", str(VENV_DIR / "Scripts" / "python.exe"),
                "--all-extras"
            ], cwd=NANOBOT_DIR, check=False)
        except SystemExit:
            print("[WARN] uv sync 失败，尝试直接安装...")
            run_command([
                "uv", "pip", "install",
                "--python", str(VENV_DIR / "Scripts" / "python.exe"),
                "-r", str(NANOBOT_DIR / "pyproject.toml"),
            ])


def ensure_config():
    """确保 nanobot 配置文件存在且 webhook channel 已启用"""
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)

    if CONFIG_FILE.exists():
        print(f"[INFO] 发现现有配置文件: {CONFIG_FILE}")
        with open(CONFIG_FILE, encoding="utf-8") as f:
            config = json.load(f)
    else:
        print(f"[INFO] 创建新配置文件: {CONFIG_FILE}")
        config = {
            "agents": {
                "defaults": {
                    "workspace": str(CONFIG_DIR / "workspace"),
                    "model": "anthropic/claude-sonnet-4",
                    "maxTokens": 8192,
                    "contextWindowTokens": 65536,
                    "temperature": 0.1,
                    "maxToolIterations": 40
                }
            },
            "channels": {},
            "providers": {}
        }

    # 启用 webhook channel
    webhook_config = {
        "enabled": True,
        "port": WEBHOOK_PORT,
        "allow_from": ["*"],
        "host": "0.0.0.0"
    }

    if "channels" not in config:
        config["channels"] = {}

    config["channels"]["webhook"] = webhook_config

    # 确保 workspace 目录存在
    workspace_path = Path(config["agents"]["defaults"]["workspace"])
    workspace_path.mkdir(parents=True, exist_ok=True)
    print(f"[INFO] Workspace 目录: {workspace_path}")

    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)

    print(f"[OK] 配置已保存到: {CONFIG_FILE}")
    print(f"[OK] Webhook channel 已启用 (端口 {WEBHOOK_PORT})")
    return True


def main():
    print("=" * 60)
    print("🦞 Lobster Pet + Nanobot 集成安装程序")
    print("=" * 60)

    # 1. 检查并安装 uv
    if not check_uv():
        install_uv()

    # 2. 创建虚拟环境
    create_venv()

    # 3. 安装 nanobot
    install_nanobot()

    # 4. 初始化配置
    print("\n" + "=" * 60)
    print("初始化 Nanobot 配置...")
    print("=" * 60)
    ensure_config()

    print("\n" + "=" * 60)
    print("[OK] 安装完成！")
    print("=" * 60)
    print("\n下一步:")
    print("  1. 编辑配置文件添加你的 API key:")
    print(f"     {CONFIG_FILE}")
    print("  2. 启动桌面宠物:")
    print("     npm start")


if __name__ == "__main__":
    main()
