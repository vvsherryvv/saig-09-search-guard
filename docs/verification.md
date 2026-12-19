# 中文一句话语义查图 · 运行与复测

## HTTP 入口

| 方法 | 路径 | 代码 |
| --- | --- | --- |
| POST | `/api/bundle` | [routes](../backend/app/api/routes.py) |
| POST | `/search` | [routes](../backend/app/api/routes.py) |
| POST | `/observe` | [routes](../backend/app/api/routes.py) |
| GET | `/static/index.html` | [main](../backend/app/main.py) |
| GET | `/` | [main](../backend/app/main.py) |

[请求与断言示例](../tests/test_semantic_search.py) · [全部测试](../tests/)

## 评测条件

先启动服务。用 11 条中文描述检索 32 张图片，检查前五名是否至少包含一个标注目标。

词表未覆盖的表达可能无法匹配。系统显式拒绝否定条件，避免把排除目标当成正向查询。

## 部署

本地端口为 `8070`。先按 [启动指南](../README.md) 准备模型。镜像从仓库根目录构建，`docker compose -f deploy/compose.yaml up --build` 仅将端口映射到本机。镜像包含构建时放入的本地模型，请按许可管理。

在已配置模型和依赖的环境中运行 `make check`。只有轻量测试通过时，不能据此认定完整推理可用。
