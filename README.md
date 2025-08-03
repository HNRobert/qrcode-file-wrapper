# QR 码文件包装器 (QR Code File Wrapper)

将本地文件编码为 base64 并生成包含下载链接的二维码。扫描二维码即可在浏览器中下载原文件。

## 功能特点

- 🔄 将任意文件编码为 base64 格式
- 📱 生成包含文件数据的二维码
- 🔗 支持 data URL 格式的直接下载
- 🎯 支持多种文件格式（文本、图片、PDF、压缩包等）
- 💡 智能 MIME 类型检测
- ⚠️ 大文件警告提示

## 安装依赖

```bash
pip install -r requirements.txt
```

或手动安装：

```bash
pip install qrcode[pil] Pillow
```

## 使用方法

### 基本用法

```bash
python main.py <文件路径>
```

### 高级用法

```bash
# 指定输出目录
python main.py /path/to/file.txt -o /output/directory

# 指定二维码文件名
python main.py /path/to/file.txt -n my_qr_code.png

# 完整示例
python main.py /path/to/file.txt -o ./output -n file_qr.png
```

### 参数说明

- `file_path`: 要编码的文件路径（必需）
- `-o, --output`: 二维码输出目录（可选，默认为当前目录）
- `-n, --name`: 二维码文件名（可选，默认为 `qr_<原文件名>.png`）

## 使用示例

### 1. 编码文本文件

```bash
python main.py test_file.txt
```

输出：

```text
📁 正在处理文件: test_file.txt
🔄 正在编码文件...
📊 文件信息:
   文件名: test_file.txt
   大小: 123 B
   Base64长度: 164 字符
🔗 正在创建下载链接...
📱 正在生成二维码...
✅ 成功!
📱 二维码已保存到: ./qr_test_file.png
🔗 下载链接: data:text/plain;base64,6L+Z5piv5LiA5Liq5rWL6K+V5paH5Lu2...

💡 使用说明:
   1. 扫描生成的二维码
   2. 在支持data URL的浏览器中打开链接
   3. 浏览器将自动下载原文件
```

### 2. 编码图片文件

```bash
python main.py image.png -o ./qrcodes
```

## 支持的文件格式

程序支持所有文件格式，并为以下格式提供正确的 MIME 类型：

- **文本**: `.txt`
- **图片**: `.jpg`, `.jpeg`, `.png`, `.gif`
- **文档**: `.pdf`, `.doc`, `.docx`, `.xls`, `.xlsx`
- **压缩**: `.zip`
- **其他**: 自动识别为 `application/octet-stream`

## 注意事项

1. **文件大小限制**: - 程序会将整个文件编码为 base64 并嵌入到二维码中

   - 建议文件大小不超过几 KB，否则生成的二维码可能难以扫描
   - 程序会在编码大文件时显示警告

2. **浏览器兼容性**:

   - 需要支持 data URL 的现代浏览器
   - 大部分移动设备和桌面浏览器都支持

3. **安全性**:
   - 文件数据完全包含在二维码中，无需外部服务器
   - 扫描二维码的用户可以直接获得文件内容

## 工作原理

1. **文件读取**: 以二进制模式读取指定文件
2. **Base64 编码**: 将文件内容编码为 base64 字符串
3. **创建 Data URL**: 根据文件类型生成相应的 data URL
4. **生成二维码**: 将 data URL 编码为二维码图片
5. **扫描使用**: 扫描二维码在浏览器中自动下载文件

## 错误处理

程序包含完善的错误处理机制：

- 文件不存在检查
- 文件读取权限检查
- Base64 编码错误处理
- 二维码生成错误处理

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

请查看 LICENSE 文件了解详细信息。
