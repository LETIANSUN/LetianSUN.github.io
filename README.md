# Letian Sun · 孙乐天

独立维护的中英文学术主页与公开简历。

- 主页：<https://letiansun.github.io/>
- 中文：<https://letiansun.github.io/zh/>
- 完整履历：<https://letiansun.github.io/cv/>
- 中文履历：<https://letiansun.github.io/zh/cv/>

## 更新内容

网页内容修改 `content/cv.json`：教育、实习、论文、项目、荣誉、技能和联系方式都在这里。每条内容同时维护 `en` 和 `zh`，避免两个版本不一致。更新 `updated` 日期，然后生成网页：

```sh
python3 scripts/build.py
```

下载链接使用本人提供的中英文原始 PDF，不重新生成、重排或删改。更新网页不会覆盖 PDF。需要更换原始文件时执行：

```sh
python3 scripts/import_cvs.py --en "/path/to/CV.pdf" --zh "/path/to/CV_孙乐天_中文版_v2.pdf"
```

以上脚本只使用 Python 标准库，不需要 Node、Ruby、Jekyll 或字体依赖。网页与下载原件分别维护；更改履历时应同时更新网页内容和本人提供的 PDF。

生成结果需要一并提交：`index.html`、`zh/`、`cv/`、`files/`、`sitemap.xml` 等。GitHub Pages 从 `master` 分支根目录发布，`.nojekyll` 保证按静态文件部署。

```sh
python3 -m http.server 8765 --bind 127.0.0.1
```

打开 <http://127.0.0.1:8765/> 预览，检查中英文、手机布局、项目展开、打印与 PDF 下载，再提交并推送到 `master`。

## 文件管理

| 文件 | 用途 |
|---|---|
| `content/cv.json` | 中英文统一内容源 |
| `scripts/build.py` | 生成主页、履历页、旧链接跳转和站点地图 |
| `scripts/import_cvs.py` | 原样导入本人提供的两份 PDF，并核对文件内容 |
| `assets/site.css`、`assets/site.js` | 页面样式与菜单、语言切换、打印行为 |
| `assets/portrait.jpg` | 个人照片，可用同名图片替换 |
| `files/Letian_Sun_CV_EN.pdf` | 本人提供的英文 CV 原件 |
| `files/Letian_Sun_CV_ZH.pdf` | 本人提供的中文 CV 原件 |

网页联系信息只包含邮箱。下载文件按本人要求使用原始 CV，内容与本人提供的文件完全一致。

研究内容以本人确认的履历为准。论文尚未提供 DOI 或论文文件时，不添加空的下载按钮；新增正式链接后可填写 `publications[].url`。

## 来源与许可

此仓库属于 LETIANSUN，GitHub 上不是 fork。2026 年 11 月已将原 Academic Pages 模板改为独立的静态网站，保留原站点地址和 Git 历史；模板示例、占位资料与 Jekyll 依赖已移除。此前版本仍可通过 Git 历史查看。原有 MIT 许可及版权声明保留在 `LICENSE` 中。
