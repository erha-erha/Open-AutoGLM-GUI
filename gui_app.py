#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Open-AutoGLM 图形界面
简洁的手机智能助理控制界面
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import subprocess
import os
import sys
import json

CONFIG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json")

# 固定的 API Key
DEFAULT_API_KEY = "6fe72cfe3197433aa264a0349c6338ab.v2XMoLZI5XlOSXIN"

class FirstTimeGuide(tk.Toplevel):
    """首次使用提示窗口"""
    def __init__(self, parent, on_complete):
        super().__init__(parent)
        self.on_complete = on_complete
        self.title("🎉 欢迎使用 Open-AutoGLM")
        self.geometry("550x480")
        self.configure(bg="#f5f5f7")
        self.transient(parent)
        self.grab_set()
        
        # 居中显示
        self.update_idletasks()
        x = (self.winfo_screenwidth() - 550) // 2
        y = (self.winfo_screenheight() - 480) // 2
        self.geometry(f"+{x}+{y}")
        
        self.never_show = tk.BooleanVar(value=False)
        self.create_widgets()
    
    def create_widgets(self):
        main_frame = tk.Frame(self, bg="#f5f5f7", padx=40, pady=30)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题
        title = tk.Label(
            main_frame,
            text="🤖 使用前请确认",
            font=("Microsoft YaHei UI", 20, "bold"),
            bg="#f5f5f7",
            fg="#1d1d1f"
        )
        title.pack(pady=(0, 20))
        
        # 步骤说明
        steps = [
            ("📱", "开启手机USB调试",
             "设置 → 关于手机 → 连续点击版本号7次\n设置 → 开发者选项 → 开启USB调试"),
            ("👆", "设置手势导航（重要）",
             "设置 → 系统 → 导航方式 → 手势导航\n（部分功能需要手势导航才能正常工作）"),
            ("🔌", "用数据线连接手机",
             "确保数据线支持数据传输（非仅充电线）\n手机弹出授权时点击「允许」"),
        ]
        
        for icon, title_text, desc in steps:
            step_frame = tk.Frame(main_frame, bg="#ffffff", padx=15, pady=12)
            step_frame.pack(fill=tk.X, pady=8)
            step_frame.configure(highlightbackground="#e5e5ea", highlightthickness=1)
            
            header = tk.Frame(step_frame, bg="#ffffff")
            header.pack(fill=tk.X)
            
            icon_label = tk.Label(header, text=icon, font=("Segoe UI Emoji", 24), bg="#ffffff")
            icon_label.pack(side=tk.LEFT, padx=(0, 10))
            
            text_frame = tk.Frame(header, bg="#ffffff")
            text_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            title_label = tk.Label(
                text_frame, text=title_text,
                font=("Microsoft YaHei UI", 11, "bold"),
                bg="#ffffff", fg="#1d1d1f", anchor="w"
            )
            title_label.pack(fill=tk.X)
            
            desc_label = tk.Label(
                text_frame, text=desc,
                font=("Microsoft YaHei UI", 9),
                bg="#ffffff", fg="#86868b", anchor="w", justify=tk.LEFT
            )
            desc_label.pack(fill=tk.X)
        
        # 不再提示勾选框
        check_frame = tk.Frame(main_frame, bg="#f5f5f7")
        check_frame.pack(fill=tk.X, pady=(20, 0))
        
        self.never_show_check = tk.Checkbutton(
            check_frame,
            text="下次不再提示",
            variable=self.never_show,
            font=("Microsoft YaHei UI", 10),
            bg="#f5f5f7",
            fg="#86868b",
            activebackground="#f5f5f7",
            selectcolor="#f5f5f7"
        )
        self.never_show_check.pack(side=tk.LEFT)
        
        # 按钮
        btn_frame = tk.Frame(main_frame, bg="#f5f5f7")
        btn_frame.pack(fill=tk.X, pady=(20, 0))
        
        start_btn = tk.Button(
            btn_frame,
            text="我已了解，开始使用 ✓",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#007aff", fg="white",
            relief=tk.FLAT, padx=30, pady=10,
            command=self.complete
        )
        start_btn.pack(expand=True)
    
    def complete(self):
        self.on_complete(self.never_show.get())
        self.destroy()


class SettingsDialog(tk.Toplevel):
    """设置对话框"""
    def __init__(self, parent, config, on_save):
        super().__init__(parent)
        self.config = config
        self.on_save = on_save
        self.title("⚙️ 设置")
        self.geometry("500x400")
        self.configure(bg="#f5f5f7")
        self.transient(parent)
        self.grab_set()
        
        # 居中显示
        self.update_idletasks()
        x = (self.winfo_screenwidth() - 500) // 2
        y = (self.winfo_screenheight() - 400) // 2
        self.geometry(f"+{x}+{y}")
        
        self.create_widgets()
    
    def create_widgets(self):
        main_frame = tk.Frame(self, bg="#f5f5f7", padx=30, pady=25)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        title = tk.Label(
            main_frame,
            text="⚙️ API 配置",
            font=("Microsoft YaHei UI", 16, "bold"),
            bg="#f5f5f7", fg="#1d1d1f"
        )
        title.pack(anchor=tk.W, pady=(0, 20))
        
        # API Key
        tk.Label(
            main_frame, text="API Key",
            font=("Microsoft YaHei UI", 10, "bold"),
            bg="#f5f5f7", fg="#1d1d1f"
        ).pack(anchor=tk.W)
        
        tk.Label(
            main_frame, text="从 open.bigmodel.cn 获取",
            font=("Microsoft YaHei UI", 9),
            bg="#f5f5f7", fg="#86868b"
        ).pack(anchor=tk.W, pady=(0, 5))
        
        self.api_key_entry = tk.Entry(
            main_frame,
            font=("Consolas", 10),
            bg="#ffffff", fg="#1d1d1f",
            relief=tk.FLAT
        )
        self.api_key_entry.pack(fill=tk.X, ipady=8)
        self.api_key_entry.insert(0, self.config.get("api_key", ""))
        self.api_key_entry.configure(highlightbackground="#e5e5ea", highlightthickness=1)
        
        # Base URL
        tk.Label(
            main_frame, text="API 地址",
            font=("Microsoft YaHei UI", 10, "bold"),
            bg="#f5f5f7", fg="#1d1d1f"
        ).pack(anchor=tk.W, pady=(15, 0))
        
        self.base_url_entry = tk.Entry(
            main_frame,
            font=("Consolas", 10),
            bg="#ffffff", fg="#1d1d1f",
            relief=tk.FLAT
        )
        self.base_url_entry.pack(fill=tk.X, ipady=8)
        self.base_url_entry.insert(0, self.config.get("base_url", "https://open.bigmodel.cn/api/paas/v4"))
        self.base_url_entry.configure(highlightbackground="#e5e5ea", highlightthickness=1)
        
        # Model
        tk.Label(
            main_frame, text="模型名称",
            font=("Microsoft YaHei UI", 10, "bold"),
            bg="#f5f5f7", fg="#1d1d1f"
        ).pack(anchor=tk.W, pady=(15, 0))
        
        self.model_entry = tk.Entry(
            main_frame,
            font=("Consolas", 10),
            bg="#ffffff", fg="#1d1d1f",
            relief=tk.FLAT
        )
        self.model_entry.pack(fill=tk.X, ipady=8)
        self.model_entry.insert(0, self.config.get("model", "autoglm-phone"))
        self.model_entry.configure(highlightbackground="#e5e5ea", highlightthickness=1)
        
        # 预设选项
        preset_frame = tk.Frame(main_frame, bg="#f5f5f7")
        preset_frame.pack(fill=tk.X, pady=(15, 0))
        
        tk.Label(
            preset_frame, text="快捷预设：",
            font=("Microsoft YaHei UI", 9),
            bg="#f5f5f7", fg="#86868b"
        ).pack(side=tk.LEFT)
        
        tk.Button(
            preset_frame, text="智谱 BigModel",
            font=("Microsoft YaHei UI", 9),
            bg="#e8e8ed", fg="#1d1d1f",
            relief=tk.FLAT, padx=8, pady=2,
            command=self.preset_zhipu
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            preset_frame, text="ModelScope",
            font=("Microsoft YaHei UI", 9),
            bg="#e8e8ed", fg="#1d1d1f",
            relief=tk.FLAT, padx=8, pady=2,
            command=self.preset_modelscope
        ).pack(side=tk.LEFT, padx=5)
        
        # 按钮
        btn_frame = tk.Frame(main_frame, bg="#f5f5f7")
        btn_frame.pack(fill=tk.X, pady=(30, 0))
        
        tk.Button(
            btn_frame, text="取消",
            font=("Microsoft YaHei UI", 10),
            bg="#e8e8ed", fg="#1d1d1f",
            relief=tk.FLAT, padx=20, pady=8,
            command=self.destroy
        ).pack(side=tk.LEFT)
        
        tk.Button(
            btn_frame, text="保存",
            font=("Microsoft YaHei UI", 10, "bold"),
            bg="#007aff", fg="white",
            relief=tk.FLAT, padx=25, pady=8,
            command=self.save
        ).pack(side=tk.RIGHT)
    
    def preset_zhipu(self):
        self.base_url_entry.delete(0, tk.END)
        self.base_url_entry.insert(0, "https://open.bigmodel.cn/api/paas/v4")
        self.model_entry.delete(0, tk.END)
        self.model_entry.insert(0, "autoglm-phone")
    
    def preset_modelscope(self):
        self.base_url_entry.delete(0, tk.END)
        self.base_url_entry.insert(0, "https://api-inference.modelscope.cn/v1")
        self.model_entry.delete(0, tk.END)
        self.model_entry.insert(0, "ZhipuAI/AutoGLM-Phone-9B")
    
    def save(self):
        new_config = {
            "api_key": self.api_key_entry.get().strip(),
            "base_url": self.base_url_entry.get().strip(),
            "model": self.model_entry.get().strip()
        }
        self.on_save(new_config)
        self.destroy()


class AutoGLMApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Open-AutoGLM 手机智能助理")
        self.root.geometry("700x650")
        self.root.configure(bg="#f5f5f7")
        
        # 设置字体
        self.title_font = ("Microsoft YaHei UI", 18, "bold")
        self.label_font = ("Microsoft YaHei UI", 10)
        self.button_font = ("Microsoft YaHei UI", 11, "bold")
        
        # 加载配置（包含 API Key）
        self.config = self.load_config()
        
        self.running = False
        self.process = None
        
        self.create_widgets()
        self.check_device_status()
        
        # 首次运行显示引导
        if self.config.get("show_guide", True):
            self.root.after(100, self.show_first_time_guide)
    
    def load_config(self):
        """加载配置"""
        default_config = {
            "api_key": DEFAULT_API_KEY,  # 使用默认 API Key
            "base_url": "https://open.bigmodel.cn/api/paas/v4",
            "model": "autoglm-phone",
            "show_guide": True
        }
        try:
            if os.path.exists(CONFIG_FILE):
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    saved = json.load(f)
                    default_config.update(saved)
        except:
            pass
        return default_config
    
    def save_config(self):
        """保存配置"""
        try:
            with open(CONFIG_FILE, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
        except:
            pass
    
    def show_first_time_guide(self):
        """显示首次使用提示"""
        def on_complete(never_show_again):
            if never_show_again:
                self.config["show_guide"] = False
                self.save_config()
        
        FirstTimeGuide(self.root, on_complete)
    
    def open_settings(self):
        """打开设置对话框"""
        def on_save(new_config):
            self.config.update(new_config)
            self.save_config()
            self.update_api_status()
            messagebox.showinfo("成功", "配置已保存！")
        
        SettingsDialog(self.root, self.config, on_save)
    
    def update_api_status(self):
        """更新 API 状态显示"""
        if self.config.get("api_key"):
            key_preview = self.config["api_key"][:8] + "..." if len(self.config["api_key"]) > 8 else self.config["api_key"]
            self.api_status_label.config(
                text=f"✅ API Key: {key_preview}",
                fg="#34c759"
            )
        else:
            self.api_status_label.config(
                text="❌ 未配置 API Key - 点击「设置」添加",
                fg="#ff3b30"
            )
    
    def create_widgets(self):
        # 主容器
        main_frame = tk.Frame(self.root, bg="#f5f5f7", padx=30, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 标题栏
        header = tk.Frame(main_frame, bg="#f5f5f7")
        header.pack(fill=tk.X)
        
        title_label = tk.Label(
            header,
            text="🤖 Open-AutoGLM",
            font=self.title_font,
            bg="#f5f5f7",
            fg="#1d1d1f"
        )
        title_label.pack(side=tk.LEFT)
        
        # 设置按钮
        settings_btn = tk.Button(
            header,
            text="⚙️ 设置",
            font=("Microsoft YaHei UI", 10),
            bg="#e8e8ed",
            fg="#1d1d1f",
            relief=tk.FLAT,
            padx=12,
            pady=4,
            command=self.open_settings
        )
        settings_btn.pack(side=tk.RIGHT)
        
        subtitle_label = tk.Label(
            main_frame,
            text="手机智能助理 · 用自然语言控制您的手机",
            font=("Microsoft YaHei UI", 10),
            bg="#f5f5f7",
            fg="#86868b"
        )
        subtitle_label.pack(anchor=tk.W, pady=(5, 15))
        
        # API 状态
        self.api_status_label = tk.Label(
            main_frame,
            text="检测中...",
            font=("Microsoft YaHei UI", 9),
            bg="#f5f5f7",
            fg="#86868b"
        )
        self.api_status_label.pack(anchor=tk.W, pady=(0, 10))
        self.update_api_status()
        
        # 设备状态卡片
        status_frame = tk.Frame(main_frame, bg="#ffffff", padx=20, pady=15)
        status_frame.pack(fill=tk.X, pady=(0, 15))
        status_frame.configure(highlightbackground="#e5e5ea", highlightthickness=1)
        
        status_header = tk.Frame(status_frame, bg="#ffffff")
        status_header.pack(fill=tk.X)
        
        status_title = tk.Label(
            status_header,
            text="📱 设备状态",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#ffffff",
            fg="#1d1d1f"
        )
        status_title.pack(side=tk.LEFT)
        
        # 按钮区域
        btn_frame = tk.Frame(status_header, bg="#ffffff")
        btn_frame.pack(side=tk.RIGHT)
        
        self.deploy_btn = tk.Button(
            btn_frame,
            text="🚀 一键部署",
            font=("Microsoft YaHei UI", 9),
            bg="#34c759",
            fg="white",
            relief=tk.FLAT,
            padx=10,
            pady=2,
            command=self.deploy_phone_env
        )
        self.deploy_btn.pack(side=tk.LEFT, padx=(0, 8))
        
        refresh_btn = tk.Button(
            btn_frame,
            text="🔄 刷新",
            font=("Microsoft YaHei UI", 9),
            bg="#e8e8ed",
            fg="#1d1d1f",
            relief=tk.FLAT,
            padx=10,
            pady=2,
            command=self.check_device_status
        )
        refresh_btn.pack(side=tk.LEFT)
        
        self.device_status_label = tk.Label(
            status_frame,
            text="检测中...",
            font=self.label_font,
            bg="#ffffff",
            fg="#86868b"
        )
        self.device_status_label.pack(anchor=tk.W, pady=(8, 0))
        
        self.keyboard_status_label = tk.Label(
            status_frame,
            text="",
            font=self.label_font,
            bg="#ffffff",
            fg="#86868b"
        )
        self.keyboard_status_label.pack(anchor=tk.W, pady=(2, 0))
        
        # 任务输入卡片
        input_frame = tk.Frame(main_frame, bg="#ffffff", padx=20, pady=15)
        input_frame.pack(fill=tk.X, pady=(0, 12))
        input_frame.configure(highlightbackground="#e5e5ea", highlightthickness=1)
        
        input_title = tk.Label(
            input_frame,
            text="✨ 输入您的任务",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#ffffff",
            fg="#1d1d1f"
        )
        input_title.pack(anchor=tk.W)
        
        input_hint = tk.Label(
            input_frame,
            text="用自然语言描述您想在手机上完成的操作",
            font=("Microsoft YaHei UI", 9),
            bg="#ffffff",
            fg="#86868b"
        )
        input_hint.pack(anchor=tk.W, pady=(2, 10))
        
        self.task_entry = tk.Entry(
            input_frame,
            font=("Microsoft YaHei UI", 12),
            bg="#f5f5f7",
            fg="#1d1d1f",
            relief=tk.FLAT,
            insertbackground="#007aff"
        )
        self.task_entry.pack(fill=tk.X, ipady=12)
        self.task_entry.insert(0, "打开微信发送消息给张三")
        self.task_entry.bind("<Return>", lambda e: self.execute_task())
        
        # 快捷任务按钮
        quick_frame = tk.Frame(input_frame, bg="#ffffff")
        quick_frame.pack(fill=tk.X, pady=(10, 0))
        
        quick_tasks = [
            "打开淘宝搜索耳机",
            "打开美团搜索火锅",
            "打开抖音刷视频"
        ]
        
        for task in quick_tasks:
            btn = tk.Button(
                quick_frame,
                text=task,
                font=("Microsoft YaHei UI", 9),
                bg="#e8e8ed",
                fg="#1d1d1f",
                relief=tk.FLAT,
                padx=10,
                pady=5,
                command=lambda t=task: self.set_task(t)
            )
            btn.pack(side=tk.LEFT, padx=(0, 8))
        
        # 执行按钮
        button_frame = tk.Frame(main_frame, bg="#f5f5f7")
        button_frame.pack(fill=tk.X, pady=(0, 12))
        
        self.execute_btn = tk.Button(
            button_frame,
            text="▶️  执行任务",
            font=self.button_font,
            bg="#007aff",
            fg="white",
            relief=tk.FLAT,
            padx=30,
            pady=12,
            command=self.execute_task
        )
        self.execute_btn.pack(side=tk.LEFT, expand=True)
        
        self.stop_btn = tk.Button(
            button_frame,
            text="⏹️  停止",
            font=self.button_font,
            bg="#ff3b30",
            fg="white",
            relief=tk.FLAT,
            padx=30,
            pady=12,
            state=tk.DISABLED,
            command=self.stop_task
        )
        self.stop_btn.pack(side=tk.LEFT, padx=(10, 0))
        
        # 输出日志卡片
        output_frame = tk.Frame(main_frame, bg="#ffffff", padx=20, pady=15)
        output_frame.pack(fill=tk.BOTH, expand=True)
        output_frame.configure(highlightbackground="#e5e5ea", highlightthickness=1)
        
        output_title = tk.Label(
            output_frame,
            text="📋 执行日志",
            font=("Microsoft YaHei UI", 11, "bold"),
            bg="#ffffff",
            fg="#1d1d1f"
        )
        output_title.pack(anchor=tk.W)
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            font=("Consolas", 10),
            bg="#1e1e1e",
            fg="#d4d4d4",
            relief=tk.FLAT,
            height=10,
            insertbackground="white"
        )
        self.output_text.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        self.output_text.insert(tk.END, "等待执行任务...\n")
        self.output_text.config(state=tk.DISABLED)
        
        # 底部状态栏
        footer = tk.Label(
            main_frame,
            text="Powered by AutoGLM · 智谱 AI",
            font=("Microsoft YaHei UI", 9),
            bg="#f5f5f7",
            fg="#86868b"
        )
        footer.pack(pady=(8, 0))
    
    def set_task(self, task):
        """设置快捷任务"""
        self.task_entry.delete(0, tk.END)
        self.task_entry.insert(0, task)
    
    def check_device_status(self):
        """检查设备连接状态"""
        def check():
            env = {**os.environ, "PATH": os.environ.get("PATH", "") + ";D:\\IDM\\platform-tools-latest-windows\\platform-tools"}
            try:
                result = subprocess.run(
                    ["adb", "devices"],
                    capture_output=True,
                    text=True,
                    timeout=5,
                    env=env
                )
                output = result.stdout
                lines = [l.strip() for l in output.split('\n') if l.strip() and 'List of devices' not in l]
                
                if lines:
                    device_info = lines[0]
                    self.root.after(0, lambda d=device_info: self.device_status_label.config(
                        text=f"✅ 已连接: {d}",
                        fg="#34c759"
                    ))
                    
                    kb_result = subprocess.run(
                        ["adb", "shell", "ime", "list", "-a"],
                        capture_output=True,
                        text=True,
                        timeout=5,
                        env=env
                    )
                    if "com.android.adbkeyboard" in kb_result.stdout:
                        self.root.after(0, lambda: self.keyboard_status_label.config(
                            text="✅ ADB Keyboard 已安装",
                            fg="#34c759"
                        ))
                    else:
                        self.root.after(0, lambda: self.keyboard_status_label.config(
                            text="❌ ADB Keyboard 未安装 - 点击「一键部署」",
                            fg="#ff3b30"
                        ))
                else:
                    self.root.after(0, lambda: self.device_status_label.config(
                        text="❌ 未检测到设备 - 请连接手机并开启USB调试",
                        fg="#ff3b30"
                    ))
                    self.root.after(0, lambda: self.keyboard_status_label.config(text="", fg="#86868b"))
            except Exception as ex:
                error_msg = str(ex)
                self.root.after(0, lambda e=error_msg: self.device_status_label.config(
                    text=f"⚠️ ADB 错误: {e}",
                    fg="#ff9500"
                ))
        
        self.device_status_label.config(text="检测中...", fg="#86868b")
        self.keyboard_status_label.config(text="", fg="#86868b")
        threading.Thread(target=check, daemon=True).start()
    
    def deploy_phone_env(self):
        """一键部署手机环境"""
        def deploy():
            env = {**os.environ, "PATH": os.environ.get("PATH", "") + ";D:\\IDM\\platform-tools-latest-windows\\platform-tools"}
            script_dir = os.path.dirname(os.path.abspath(__file__))
            apk_path = os.path.join(script_dir, "ADBKeyboard.apk")
            
            self.log("🚀 开始部署手机环境...")
            self.log("-" * 50)
            
            self.log("1. 检查设备连接...")
            result = subprocess.run(["adb", "devices"], capture_output=True, text=True, env=env)
            lines = [l.strip() for l in result.stdout.split('\n') if l.strip() and 'List of devices' not in l]
            if not lines:
                self.log("❌ 未检测到设备，请连接手机并开启USB调试")
                return
            device_id = lines[0].split()[0]
            self.log(f"   ✅ 已连接设备: {device_id}")
            
            if not os.path.exists(apk_path):
                self.log("2. 下载 ADB Keyboard APK...")
                try:
                    import urllib.request
                    url = "https://github.com/senzhk/ADBKeyBoard/raw/master/ADBKeyboard.apk"
                    urllib.request.urlretrieve(url, apk_path)
                    self.log("   ✅ 下载完成")
                except Exception as e:
                    self.log(f"   ❌ 下载失败: {e}")
                    return
            else:
                self.log("2. ADB Keyboard APK 已存在")
            
            self.log("3. 安装 ADB Keyboard...")
            result = subprocess.run(["adb", "install", "-r", apk_path], capture_output=True, text=True, env=env)
            if "Success" in result.stdout:
                self.log("   ✅ 安装成功")
            else:
                self.log(f"   ⚠️ {result.stdout} {result.stderr}")
            
            self.log("4. 启用输入法...")
            subprocess.run(["adb", "shell", "ime", "enable", "com.android.adbkeyboard/.AdbIME"], capture_output=True, text=True, env=env)
            subprocess.run(["adb", "shell", "ime", "set", "com.android.adbkeyboard/.AdbIME"], capture_output=True, text=True, env=env)
            self.log("   ✅ 输入法已启用")
            
            self.log("-" * 50)
            self.log("🎉 部署完成！")
            self.root.after(500, self.check_device_status)
        
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.DISABLED)
        threading.Thread(target=deploy, daemon=True).start()
    
    def log(self, message):
        """添加日志"""
        def update():
            self.output_text.config(state=tk.NORMAL)
            self.output_text.insert(tk.END, message + "\n")
            self.output_text.see(tk.END)
            self.output_text.config(state=tk.DISABLED)
        self.root.after(0, update)
    
    def execute_task(self):
        """执行任务"""
        if self.running:
            return
        
        if not self.config.get("api_key"):
            messagebox.showwarning("提示", "请先在设置中配置 API Key")
            self.open_settings()
            return
        
        task = self.task_entry.get().strip()
        if not task:
            messagebox.showwarning("提示", "请输入任务内容")
            return
        
        self.running = True
        self.execute_btn.config(state=tk.DISABLED, bg="#86868b")
        self.stop_btn.config(state=tk.NORMAL)
        
        self.output_text.config(state=tk.NORMAL)
        self.output_text.delete(1.0, tk.END)
        self.output_text.config(state=tk.DISABLED)
        
        self.log(f"🚀 开始执行任务: {task}")
        self.log("-" * 50)
        
        def run():
            try:
                script_dir = os.path.dirname(os.path.abspath(__file__))
                main_py = os.path.join(script_dir, "main.py")
                python_exe = os.path.join(script_dir, "venv", "Scripts", "python.exe")
                
                if not os.path.exists(python_exe):
                    python_exe = sys.executable
                
                env = os.environ.copy()
                env["PATH"] = env.get("PATH", "") + ";D:\\IDM\\platform-tools-latest-windows\\platform-tools"
                env["PYTHONIOENCODING"] = "utf-8"
                
                cmd = [
                    python_exe, main_py,
                    "--base-url", self.config["base_url"],
                    "--model", self.config["model"],
                    "--apikey", self.config["api_key"],
                    task
                ]
                
                self.log(f"执行命令: python main.py ...")
                
                self.process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    bufsize=1,
                    cwd=script_dir,
                    env=env,
                    encoding='utf-8',
                    errors='replace'
                )
                
                for line in self.process.stdout:
                    if not self.running:
                        break
                    self.log(line.rstrip())
                
                self.process.wait()
                
                if self.running:
                    if self.process.returncode == 0:
                        self.log("\n✅ 任务执行完成!")
                    else:
                        self.log(f"\n❌ 任务执行失败 (退出码: {self.process.returncode})")
                
            except Exception as e:
                self.log(f"\n❌ 错误: {str(e)}")
            finally:
                self.running = False
                self.root.after(0, self.reset_buttons)
        
        threading.Thread(target=run, daemon=True).start()
    
    def stop_task(self):
        """停止任务"""
        self.running = False
        if self.process:
            self.process.terminate()
            self.log("\n⏹️ 任务已停止")
        self.reset_buttons()
    
    def reset_buttons(self):
        """重置按钮状态"""
        self.execute_btn.config(state=tk.NORMAL, bg="#007aff")
        self.stop_btn.config(state=tk.DISABLED)


def main():
    root = tk.Tk()
    app = AutoGLMApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()