# TDXLocalKit 性能基准策略

> 本文档定义 TDXLocalKit 性能测试的场景、指标、记录方式和优化方向。  
> 初期不设置强制阈值，但应保留基准记录。

---

## 1. 性能目标

TDXLocalKit 的性能目标：

1. 单证券日线读取应快速；
2. `read_last(n)` 不应全量解析大文件；
3. 分钟线大文件应支持迭代或范围读取；
4. 批量读取不应默认一次性加载全市场分钟线；
5. 缓存应避免重复解析证券档案和交易日历；
6. 性能优化不得牺牲解析正确性。

---

## 2. 性能测试场景

### 2.1 DAY 日线

```text
1. 单证券全量读取
2. 单证券 read_last(250)
3. 单证券 read_range(start, end)
4. 批量读取 100 只证券
5. 批量读取一个市场
```

### 2.2 分钟线

```text
1. lc1 全量读取
2. lc5 全量读取
3. read_last
4. read_range
5. iterator 读取
```

### 2.3 证券档案

```text
1. 单市场 TNF 解析
2. 三市场 TNF 解析
3. 缓存命中读取
```

### 2.4 交易日历

```text
1. needini 解析
2. is_trading_day 批量调用
3. trading_days 年度生成
```

---

## 3. 指标

记录：

| 指标 | 说明 |
|---|---|
| elapsed_ms | 耗时 |
| record_count | 记录数 |
| file_size | 文件大小 |
| memory_peak | 峰值内存 |
| parser | parser 名称 |
| python_version | Python 版本 |
| os | 操作系统 |
| sample_type | synthetic / real |

---

## 4. benchmark 记录格式

建议记录到：

```text
docs/performance-records/
```

示例：

```markdown
# Performance Record - YYYY-MM-DD

| 场景 | 文件大小 | 记录数 | 耗时 ms | 内存 MB | 备注 |
|---|---:|---:|---:|---:|---|
| day full read | 120KB | 3800 | 12 | 5 | synthetic |
```

---

## 5. 性能测试命令

建议：

```bash
pytest tests/performance -m performance
```

默认 CI 不运行 performance。

---

## 6. 环境变量

真实样本路径可通过环境变量指定：

```text
TDXLOCALKIT_PERF_ROOT=D:/your_tdx_path
```

如果未设置，则跳过真实样本性能测试。

---

## 7. 优化优先级

| 优化 | 优先级 |
|---|---|
| read_last 使用文件 seek | P0 |
| read_range 日期定位 | P1 |
| mmap | P1 |
| iterator | P1 |
| metadata 缓存 | P1 |
| 并发批量读取 | P2 |
| SQLite/DuckDB 缓存 | P2 |

---

## 8. 禁止事项

1. 不得为了性能丢弃 unknown 字段；
2. 不得为了性能绕过校验；
3. 不得默认全量读取所有分钟线；
4. 不得在 parser 中引入 pandas 加速；
5. 不得让性能测试依赖开发者本机路径。
