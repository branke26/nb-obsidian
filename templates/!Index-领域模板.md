## 最近更新

```dataview
TABLE WITHOUT ID file.link AS "笔记", dateformat(file.mtime, "yyyy-MM-dd HH:mm") AS "修改时间"
WHERE startswith(file.path, this.file.folder + "/") AND file.path != this.file.path
SORT file.mtime DESC, file.name ASC
LIMIT 5
```

## 内容列表

```dataview
TABLE WITHOUT ID
  file.link AS "笔记",
  choice(file.folder = this.file.folder, "—", replace(file.folder, this.file.folder + "/", "")) AS "子目录",
  join(nonnull(list(type, status, source)), " · ") AS "标注",
  dateformat(file.mtime, "yyyy-MM-dd") AS "更新"
WHERE startswith(file.path, this.file.folder + "/") AND !startswith(file.name, "!Index-")
SORT file.mtime DESC
```

## 主题浏览

| 主题 | 笔记 |
| --- | --- |
| 示例主题 | |
