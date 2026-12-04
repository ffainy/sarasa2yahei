# Sarasa2Yahei

把 [Sarasa Gothic](https://github.com/be5invis/Sarasa-Gothic) 的 unhinted TTF 伪装成 Windows 的微软雅黑 / 宋体，方便直接替换系统字体。

## 产物

每种语言风格产出五个字体：

| 文件 | 内容 |
| --- | --- |
| `msyh.ttc` | Microsoft YaHei / Microsoft YaHei UI |
| `msyhbd.ttc` | 上述两者的 Bold |
| `msyhl.ttc` | 上述两者的 Light |
| `simsun.ttc` | SimSun / NSimSun |
| `simsunb.ttf` | SimSun-ExtB |

风格：CL = Classical Orthography，SC = Simplified Chinese Regional Orthography。

## 上游与版本

- 上游：be5invis/Sarasa-Gothic 的 `SarasaUiSC-TTF-Unhinted-<ver>.7z` 与 `SarasaUiCL-TTF-Unhinted-<ver>.7z`。
- release tag 直接沿用上游版本号（如 `v1.0.44`），资产名为 `<style>-unhinted-<family>-<tag>.7z`。
- 生成时 name 表的版本与家族名由 `utils.py` 重写，所以产物版本与上游一致。

## 自动构建

workflow：`.github/workflows/build.yml`（仅 main 分支）。

1. 每天 00:00 UTC 检查上游 latest release；也可在 Actions 页手动 `workflow_dispatch`。
2. 按精确文件名挑选上游压缩包，要求每个 family 恰好一个匹配；失败会打印全部上游资产名。
3. 只有当前 tag 的 release 缺失或资产不完整时才构建。
4. 构建前用 7z 校验压缩包，生成后用 `validate_fonts.py`（fonttools）校验面数、家族名、版本号与字形数。
5. 发布成功后写入 `.upstream-version` 并提交（提交信息带 `[skip ci]`）。
6. 若仓库连续 45 天没有提交，空闲运行会更新 `.keepalive` 并提交，避免 GitHub 在 60 天不活跃后禁用定时任务。

## 本地运行

依赖：fontforge（含 python3-fontforge）、p7zip、fonttools。

可用环境变量覆盖目录：

- `FONT_DOWNLOAD_DIR`（默认 `/tmp/fonts`）：上游 TTF 与中间产物目录。
- `FONT_OUTPUT_DIR_CL` / `FONT_OUTPUT_DIR_SC`（默认 `$FONT_DOWNLOAD_DIR/cl`、`$FONT_DOWNLOAD_DIR/sc`）：输出目录。

```sh
mkdir -p "$FONT_DOWNLOAD_DIR/cl" "$FONT_DOWNLOAD_DIR/sc"
python3 exec_cl.py
python3 exec_sc.py
python3 validate_fonts.py v1.0.44 "$FONT_OUTPUT_DIR_CL" "$FONT_OUTPUT_DIR_SC"
```

## Credits

[Sarasa Gothic](https://github.com/be5invis/Sarasa-Gothic) · [yahei-sarasa](https://github.com/chenh96/yahei-sarasa)
