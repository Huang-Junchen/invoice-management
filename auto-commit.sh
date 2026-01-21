#!/bin/bash
# 自动提交脚本 - 监控文件变化并自动提交

PROJECT_DIR="/mnt/d/Project/Invoice"
cd "$PROJECT_DIR" || exit 1

# 检查是否有更改
if ! git diff-index --quiet HEAD --; then
    # 获取变更的文件列表
    CHANGED_FILES=$(git diff-index --name-only HEAD --)

    # 生成提交信息
    COMMIT_MSG="自动提交: $(date '+%Y-%m-%d %H:%M:%S')

变更文件:
$(echo "$CHANGED_FILES" | sed 's/^/- /')"

    # 添加所有更改
    git add .

    # 提交更改
    git commit -m "$COMMIT_MSG"

    echo "✅ 已自动提交更改"
else
    echo "没有检测到文件更改"
fi
