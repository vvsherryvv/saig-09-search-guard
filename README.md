# 09 · 中文一句话语义查图

把中文描述分解为目标词和时间、点位条件，对候选图的全图与局部特征做语义排序。

[源码导读](#源码导读) · [系统架构](docs/ARCHITECTURE.md) · [接口与复测](docs/verification.md) · [样例数据](sample_data/) · [交付材料](deliverables/) · [模型清单](models/README.md)

![中文一句话语义查图演示](deliverables/09/09-1.png)

## 源码导读

| 环节 | 实现 |
| --- | --- |
| 词表与否定判断 | [`backend/app/algorithms/lexicon.py`](backend/app/algorithms/lexicon.py) |
| 文本编码 | [`backend/app/algorithms/text_embedding.py`](backend/app/algorithms/text_embedding.py) |
| 背景校正 | [`backend/app/algorithms/ranking.py`](backend/app/algorithms/ranking.py) |
| 检索服务 | [`backend/app/services/retrieval.py`](backend/app/services/retrieval.py) |
| 前端交互 | [`frontend/src/views/retrieval.js`](frontend/src/views/retrieval.js) |
| 回归测试 | [`tests/test_semantic_search.py`](tests/test_semantic_search.py) |

[后端入口](backend/app/main.py) 负责组装 FastAPI 服务。浏览器从 [前端入口](frontend/src/main.js) 加载交互逻辑，沿用 `/static` 资源地址，无需额外启动前端服务器。

词表未覆盖的表达可能无法匹配。系统显式拒绝否定条件，避免把排除目标当成正向查询。

## 本地运行

建议使用 Python 3.12 和 Node.js 22。请在仓库根目录运行命令。模型权重未随 Git 源码分发，放在 `models/` 下。联网准备机可用 `bash scripts/download_models.sh` 获取并校验 `ViT-B-16.pt`。

```bash
make install
make dev
```

打开 [本地页面](http://127.0.0.1:8070/)。环境已就绪时可直接 `bash start.sh`。端口可通过 `PORT` 修改。

## 验证

- `make lint` 检查 Python 与 JavaScript 语法。
- `make test` 执行测试。[GitHub Actions](.github/workflows/ci.yml) 只运行无需模型的检查。
- `make benchmark` 复测本题。先启动服务。用 11 条中文描述检索 32 张图片，检查前五名是否至少包含一个标注目标。

详见 [接口、评测条件与部署](docs/verification.md) 和 [开源许可](LICENSE)。

## 演示与兼容性

[五分钟演示](deliverables/09/demo.md) · [一页说明](deliverables/09/summary.pdf)

本仓库默认打开 #09，可单独启动。原导航 `/?7` 至 `/?10` 保留。其他页面按需从 [前端兼容目录](frontend/src/compat/) 加载，对应接口见 [后端兼容目录](backend/app/compat/)。外部帧库可选，独立试运行使用 `sample_data/` 下的静态样图。

[历史联测记录](evaluation/reports/) 包含多题数据。本题的复测口径见上文。样例结果不代表真实街区的准确率。
