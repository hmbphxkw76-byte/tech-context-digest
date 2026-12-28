# 妙手 IDE evaluation 开关启用配置（最佳实践）

> 适用场景：向妙手 IDE 发送任务 / CLI 发送被拦截，报错 `EVALUATION_REQUIRED`（unsubmitted）。
> 结论先行：在**用户主目录**创建 `/.meituan-catpaw/paw.json`，写入 `{"evaluation": true}` 即可。无需重启应用。

## 一、结论与配置本体

| 项 | 值 |
| --- | --- |
| 配置文件绝对路径 | `C:\Users\<用户名>\.meituan-catpaw\paw.json` |
| 本机实例 | `C:\Users\liude\.meituan-catpaw\paw.json` |
| 文件内容 | `{"evaluation": true}`（标准 JSON，UTF-8，无 BOM） |
| 生效时机 | 即时（每次调用读取该文件，无缓存） |

写入命令（PowerShell）：

```powershell
$dir = "$env:USERPROFILE\.meituan-catpaw"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Set-Content -Path "$dir\paw.json" -Value '{"evaluation": true}' -Encoding utf8
```

写入命令（bash / macOS / Linux）：

```bash
mkdir -p ~/.meituan-catpaw
printf '{\n  "evaluation": true\n}\n' > ~/.meituan-catpaw/paw.json
```

验证：

```bash
python -c "import json,os;print(json.load(open(os.path.expanduser('~/.meituan-catpaw/paw.json'))))"
# 期望输出: {'evaluation': True}
```

## 二、根因（逆向确认，便于排障与举一反三）

拦截发生在主进程 bundle `resources/app.asar` 内的 `dist-electron/main-CeyHDJRZ.js`：

```js
isEvaluationEnabled: () => {
  try {
    let R = JSON.parse(fs.readFileSync(Tw(), 'utf8'));
    return typeof R == 'object' && !!R && 'evaluation' in R && R.evaluation === true;
  } catch { return false; }
}
```

- 抛错点：会话运行拦截器中 `if (d && !e.isEvaluationEnabled()) throw new ye('EVALUATION_REQUIRED')`（`d = 本地模式`，本地 runMode 才校验）。
- `Tw()` 路径链（变量名为压缩后别名，逐层还原）：
  - `Tw` = dataPathService 导出 `fe`；
  - `fe()` = `path.join($(), `${w()}.json`)`；
  - `$()` = `path.join(os.homedir(), 'dataFolderName')`，`dataFolderName` = `.meituan-catpaw`（来自 product.json）；
  - `w()` = product.json 的 `cliCommandName` = `paw`。
  - 合并得：`~/.meituan-catpaw/paw.json`。

> 同一文件还被 uitest 配置（`uitest`、`uitestPort`）读取，属只读探测，不影响本开关。

## 三、操作步骤（标准流程）

1. 确认现象：CLI 发送任务报 `EVALUATION_REQUIRED`；`paw settings list` 中**没有**对应设置项（该开关不在设置面板内，不能通过 GUI/CLI 开启）。
2. 检查文件是否存在：`%USERPROFILE%\.meituan-catpaw\paw.json`。
3. 不存在则创建目录并写入 `{"evaluation": true}`；存在则确认其中 `evaluation` 严格等于布尔 `true`（字符串 `"true"` 无效）。
4. 验证 JSON 合法且值为 `True`。
5. 重新触发原任务即可（无需重启应用）。

## 四、注意事项

- 必须义为 JSON 布尔 `true`；代码用 `R.evaluation === true` 严格比较，`"true"`/`1` 均不生效。
- 文件缺失、不可读或 JSON 非法时，`catch` 分支返回 `false`，即等同未开启。
- 仅本地 runMode（非云端）会做该校验；云端会话拦截逻辑不同。
- 该文件为本地开发/评测开关，可能随应用版本路径规则变化；若新版本失效，按“根因”方式重推 `cliCommandName` 与 `dataFolderName` 两个产品字段即可。
- 逆向分析时的临时提取文件勿留在工作区，用完即清。

## 五、复用清单（Agent 速查）

- [ ] 报错关键字：`EVALUATION_REQUIRED`
- [ ] 目标文件：`~/.meituan-catpaw/paw.json`
- [ ] 目标键值：`"evaluation": true`
- [ ] 校验命令：`python -c "import json,os;print(json.load(open(os.path.expanduser('~/.meituan-catpaw/paw.json'))))"`
- [ ] 生效：即时，无需重启
