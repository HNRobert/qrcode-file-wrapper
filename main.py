#!/usr/bin/env python3
"""
QR Code File Wrapper
将本地文件编码为base64并生成包含下载链接的二维码

功能：
1. 读取本地文件
2. 将文件内容编码为base64
3. 生成包含文件数据的下载链接
4. 创建对应的二维码图片

使用方法：
python qr_file_encoder.py <文件路径>
"""

import os
import sys
import base64
import qrcode
import argparse
from urllib.parse import quote
from pathlib import Path
from PIL import Image
import json


def encode_file_to_base64(file_path):
    """
    将文件编码为base64字符串

    Args:
        file_path (str): 文件路径

    Returns:
        tuple: (base64_string, filename, file_size)
    """
    try:
        with open(file_path, 'rb') as file:
            file_content = file.read()
            base64_content = base64.b64encode(file_content).decode('utf-8')
            filename = os.path.basename(file_path)
            file_size = len(file_content)
            return base64_content, filename, file_size
    except FileNotFoundError:
        raise FileNotFoundError(f"文件不存在: {file_path}")
    except Exception as e:
        raise Exception(f"读取文件时出错: {str(e)}")


def create_download_link(base64_content, filename):
    """
    创建包含base64数据的下载链接

    Args:
        base64_content (str): base64编码的文件内容
        filename (str): 文件名

    Returns:
        str: data URL格式的下载链接
    """
    # 根据文件扩展名确定MIME类型
    file_extension = Path(filename).suffix.lower()
    mime_types = {
        '.txt': 'text/plain',
        '.pdf': 'application/pdf',
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.zip': 'application/zip',
        '.doc': 'application/msword',
        '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        '.xls': 'application/vnd.ms-excel',
        '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    }

    mime_type = mime_types.get(file_extension, 'application/octet-stream')

    # 创建data URL
    data_url = f"data:{mime_type};base64,{base64_content}"

    return data_url


def create_info_qr_code(filename, file_size, output_path=None, qr_filename=None):
    """
    为大文件创建包含文件信息的二维码

    Args:
        filename (str): 文件名
        file_size (int): 文件大小
        output_path (str): 输出路径
        qr_filename (str): 二维码文件名

    Returns:
        str: 生成的二维码文件路径
    """
    file_info = {
        "filename": filename,
        "size": format_file_size(file_size),
        "size_bytes": file_size,
        "message": "文件太大无法直接嵌入二维码",
        "suggestion": "请考虑使用文件分享服务或压缩文件"
    }

    info_text = f"""文件信息:
文件名: {filename}
大小: {format_file_size(file_size)}
状态: 文件太大，无法嵌入二维码
建议: 请压缩文件或使用在线分享服务"""

    if qr_filename is None:
        name_without_ext = Path(filename).stem
        qr_filename = f"info_{name_without_ext}.png"

    return generate_qr_code(info_text, output_path, qr_filename)


def generate_qr_code(data, output_path=None, filename="qr_code.png"):
    """
    生成二维码

    Args:
        data (str): 要编码的数据
        output_path (str): 输出路径，如果为None则保存到当前目录
        filename (str): 输出文件名

    Returns:
        str: 生成的二维码文件路径
    """
    # 检查数据大小，如果太大则无法生成二维码
    if len(data) > 7000:  # QR码的实际容量限制
        raise ValueError(f"数据太大无法生成二维码！数据长度: {len(data)} 字符\n"
                         f"QR码最大容量约为7000字符，建议使用更小的文件。")

    # 创建QR码实例
    qr = qrcode.QRCode(
        version=1,  # 控制二维码的大小
        error_correction=qrcode.ERROR_CORRECT_L,  # 错误纠正级别
        box_size=10,  # 每个小方格的像素数
        border=4,  # 边框的厚度
    )

    # 添加数据
    qr.add_data(data)
    qr.make(fit=True)

    # 创建二维码图片
    qr_image = qr.make_image(fill_color="black", back_color="white")

    # 确定输出路径
    if output_path is None:
        output_path = os.getcwd()

    qr_file_path = os.path.join(output_path, filename)

    # 保存图片
    with open(qr_file_path, 'wb') as f:
        qr_image.save(f)

    return qr_file_path


def format_file_size(size_bytes):
    """
    格式化文件大小显示

    Args:
        size_bytes (int): 文件大小（字节）

    Returns:
        str: 格式化后的文件大小
    """
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.2f} KB"
    elif size_bytes < 1024 * 1024 * 1024:
        return f"{size_bytes / (1024 * 1024):.2f} MB"
    else:
        return f"{size_bytes / (1024 * 1024 * 1024):.2f} GB"


def main():
    """主函数"""
    parser = argparse.ArgumentParser(
        description='将本地文件编码为base64并生成包含下载链接的二维码',
        epilog='示例: python qr_file_encoder.py /path/to/your/file.txt'
    )

    parser.add_argument('file_path', help='要编码的文件路径')
    parser.add_argument('-o', '--output', help='二维码输出目录', default=None)
    parser.add_argument('-n', '--name', help='二维码文件名', default=None)
    parser.add_argument('--info-only', action='store_true',
                        help='仅生成包含文件信息的二维码（适用于大文件）')

    # 如果没有提供参数，显示帮助信息
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(1)

    args = parser.parse_args()

    file_path = args.file_path
    output_dir = args.output
    qr_filename = args.name
    info_only = args.info_only

    try:
        # 检查文件是否存在
        if not os.path.exists(file_path):
            print(f"❌ 错误: 文件不存在 - {file_path}")
            sys.exit(1)

        print(f"📁 正在处理文件: {file_path}")

        # 编码文件为base64
        print("🔄 正在编码文件...")
        base64_content, filename, file_size = encode_file_to_base64(file_path)

        print(f"📊 文件信息:")
        print(f"   文件名: {filename}")
        print(f"   大小: {format_file_size(file_size)}")
        print(f"   Base64长度: {len(base64_content)} 字符")

        # 如果用户指定只生成信息二维码或文件太大
        if info_only or len(base64_content) > 7000:
            if len(base64_content) > 7000 and not info_only:
                print("❌ 错误: 文件太大，无法生成包含文件内容的二维码")
                print(f"   Base64编码后数据长度: {len(base64_content)} 字符")
                print("   QR码最大容量约为7000字符")
                print("💡 正在生成包含文件信息的二维码...")
            else:
                print("💡 生成包含文件信息的二维码...")

            # 生成信息二维码
            try:
                qr_file_path = create_info_qr_code(
                    filename, file_size, output_dir, qr_filename)
                print(f"✅ 成功!")
                print(f"📱 信息二维码已保存到: {qr_file_path}")
                print("\n💡 使用说明:")
                print("   1. 扫描二维码查看文件信息")
                print("   2. 考虑压缩文件或使用在线分享服务")
                return
            except Exception as e:
                print(f"❌ 生成信息二维码失败: {str(e)}")
                sys.exit(1)

        # 检查数据大小警告（针对可处理的文件）
        elif len(base64_content) > 2000:
            print("⚠️  警告: 编码后的数据较大，生成的二维码可能难以扫描")
            print("   建议使用较小的文件或考虑其他传输方式")

        # 创建下载链接
        print("🔗 正在创建下载链接...")
        download_link = create_download_link(base64_content, filename)

        # 生成二维码文件名
        if qr_filename is None:
            name_without_ext = Path(filename).stem
            qr_filename = f"qr_{name_without_ext}.png"

        # 生成二维码
        print("📱 正在生成二维码...")
        try:
            qr_file_path = generate_qr_code(
                download_link, output_dir, qr_filename)
        except ValueError as e:
            print(f"❌ {str(e)}")
            sys.exit(1)

        print(f"✅ 成功!")
        print(f"📱 二维码已保存到: {qr_file_path}")
        print(f"🔗 下载链接: {download_link[:100]}...")
        print("\n💡 使用说明:")
        print("   1. 扫描生成的二维码")
        print("   2. 在支持data URL的浏览器中打开链接")
        print("   3. 浏览器将自动下载原文件")

    except FileNotFoundError as e:
        print(f"❌ 文件错误: {str(e)}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 程序错误: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
