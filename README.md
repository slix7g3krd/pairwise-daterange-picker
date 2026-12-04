# pairwise-daterange-picker

## 领域

应用开发

## 主题

日期区间选择器

## 说明

区间按起止约束、快捷按含当天、方向按自动纠正。

## 目录

- `web/__init__.py`
- `web/daterange.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_daterange.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
