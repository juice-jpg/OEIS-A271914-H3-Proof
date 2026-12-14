# A271914 三行猜想的形式化验证

## 验证范围

最终定理是 `OMA.solution : OMA.R_oeis_a271914_R1.H3`。展开后，命题为

```lean
∀ n : ℕ, 4 < n →
  (Odd n → T n 3 = n + 1) ∧ (Even n → T n 3 = n + 2)
```

这里的 $T$ 与上游一致，在所有满足条件的格点子集上对基数取上确界。三点必须互不相同且不共线，两条边的平方长度在整数中相等就构成禁止情形。证明包括任意宽度的上界和达到上界的构造。它只回答 H3，未证明其余三个分支，也不判断首证归属。

## 在本地复核

安装 Git 及由 elan 管理的 Lean 后，解压并进入含有 `lakefile.toml` 的文件夹。在 PowerShell 或 Bash 运行以下命令。首次构建需要联网，依赖未打包。

```sh
lake exe cache get
lake build
lake env lean Check.lean
```

最后一条命令用 H3 的展开式再次检查类型。输出应为

```text
'OMA.solution' depends on axioms: [propext, Classical.choice, Quot.sound]
```

这三个是本次证明使用的标准公理。若报告中出现 `sorryAx`，则该次验证不符合预期。还可以独立重放编译出的证明。

```sh
lake env leanchecker --verbose Proof
```

## 证明和原稿的对应关系

- `docs/PROOF.zh-CN.md` 是来稿压缩包中的文字稿。形式化保留了几何排除、空列配对、延伸引理、空列引理和首个偏离列的论证。
- `freeNeighbor` 直接给每一个内部双点列找一个相邻空列，且该空列另一侧没有双点列。`count` 证明所选空列彼此不同。取等时每个空列都被用到，因而能推出后续反证需要的局部性质。
- 只有两条外行时，`outerBound` 用四列分块替代了原稿中更强的两行引理。相距两列的两个外行点对组成正方形，每个正方形至多取两点。四列可以分成两个这样的正方形。对剩余的零至三列分别计数，足以得到 H3 所需的上界。
- `model` 用同一个构造覆盖两种奇偶性。奇数宽时，右端双点放在网格外一列，随后用 `realize` 限制到真实网格。
- 原稿的 Python 实验作为补充单独保留。运行 `python -B check_h3.py` 可核对 29 种构造和宽度 1 至 10 的穷举，输出与来稿一致。Lean 证明不依赖这些结果。

## 上游复核

独立工程从上游提取几何定义和 H3，缩小 Mathlib 的导入范围并删去不相关的总命题。提交文件与 `Proof.lean` 字节相同。在 [open-math-agents](https://github.com/lefttosolve2/open-math-agents) 中，它的相对路径为 `proofs/oeis-a271914.R1.H3.lean`。上游已有定义文件，提交 H3 无需覆盖它们。

本次另用上游原始 statement 和 reduction 编译。原始 statement 的合取命题 `main` 自带占位符，因此原文件编译时会有一条警告。H3 是独立的命题定义。检查器已对最终定理追踪公理依赖，结果不含该占位符。独立工程的 Lean 源码也没有保留这一合取命题。

工具链为 Lean 4.33.1。Mathlib 固定于 `0df444a360eaa60ab8c11dca51a86af692955474`，对应上游目录指定的 formal-conjectures 提交 `9097e2f90e66d2f6244209cb1c07f7120d17ec53`。本地运行使用 Lake 的包路径覆盖加载同版本依赖，交付清单保留可移植的 Git 地址。构建及审计输出见 `evidence/`。这些记录只反映本地验证，远程审查状态以上游项目为准。

## 如何阅读检查记录

| 文件 | 核对内容 |
| --- | --- |
| `evidence/lakebuild.log` | 独立项目的 Lake 构建结果 |
| `evidence/standalone-audit.log` | H3 展开式和最终定理依赖 |
| `evidence/replay-proof.log` | 仅重放项目证明模块，退出码为 0 |
| `evidence/replay-fresh.log` | 用 `lake env leanchecker --fresh --verbose Proof` 从空环境重放整个导入链，退出码为 0 |
| `evidence/lint-result.json` | 上游工具识别提交路径、类型和目标定理 |
| `evidence/merged-lint.json` | 上游检查器扫描已合并的两个依赖文件 |
| `evidence/upstream-statement.log` | 外部合取命题的占位符警告，仅出现在上游原始文件中 |
| `evidence/upstream-audit.log` | 使用上游定义及定理类型检查器的复核结果 |
| `evidence/upstream-sha256.txt` | 本次用到的上游文件及提交版证明的摘要 |
| `evidence/python-check.log` | 原稿附带的有限测试结果 |

项目根目录的 `SHA256SUMS` 可用于检查解压后的文件完整性。上游单文件和独立工程的证明共用同一个 SHA-256 摘要。

## 上游提交脚本的本地结果

在上游的项目结构中，使用原版 `tools/check.sh`、原版题面和 R1 拆分文件，设置 `OMA_FC` 指向指定提交的 formal-conjectures 工作副本，并开启 `OMA_LINT_MERGED=1`。本次运行的命令为

```sh
bash tools/check.sh proofs/oeis-a271914.R1.H3.lean verdict.json
```

结果保存在 `evidence/verdict.json`，其中 `verdict` 为 `accepted`，目标为 `OMA.R_oeis_a271914_R1.H3`，错误列表为空。各阶段耗时见 `evidence/check-run.log`。该命令针对装有上游工具和依赖的项目工作副本，普通独立复核只需前文的 Lake 命令。
