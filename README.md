# FastAPI和FastMCP实现数据导出pdf

## Windows解决方案

### 使用 **MSYS2** 安装依赖

> ⚠️ 注意：仅用 `pip install weasyprint` 在 Windows 上是不够的！必须安装原生依赖。 

### 第一步：安装 MSYS2

1. 前往官网下载安装 https://www.msys2.org/
2. 安装时**保留默认路径**（例如：`C:\msys64`）
3. 安装完成后，打开 **MSYS2 MinGW 64-bit**（不要用 MSYS2 终端）

### 第二步：在 MSYS2 中安装 Pango 和依赖

在 MSYS2 MinGW 64-bit 终端中依次运行：

```bash
pacman -Syu
```

> 如果提示关闭窗口，请关闭并重新打开 **MSYS2 MinGW 64-bit** 

再运行：

```bash
pacman -S mingw-w64-x86_64-pango \
          mingw-w64-x86_64-gtk3 \
          mingw-w64-x86_64-librsvg
```

这会安装 `libgobject-2.0-0.dll`、`libpango-1.0-0.dll` 等核心库。

### 第三步：设置环境变量

WeasyPrint 需要知道去哪里找这些 `.dll` 文件。

- 打开 **系统环境变量**

- 新增用户环境变量：

  ```
  变量名：WEASYPRINT_DLL_DIRECTORIES
  变量值：C:\msys64\mingw64\bin
  ```

  > ✅ 路径必须是你 MSYS2 的 `mingw64\bin` 路径（如果你装在其他位置，请对应修改） 

- 保存后，**重启你的终端或 IDE（如 VS Code / PyCharm）**