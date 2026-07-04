# Xiaohongshu Workflow

## Confirmed Topic Authorization

Once the user gives a definite Xiaohongshu topic or says `确认`, `做这个`, `两个都做`, or similar, treat it as authorization for the full Xiaohongshu chain:

1. source verification,
2. publish package,
3. formal image generation,
4. copy images into the workspace,
5. prepare JPG publishing assets,
6. publish,
7. read back list and detail,
8. write publish record.

Stop only on:

- source conflict,
- formal image-generation tool unavailable,
- account/credential/login issue,
- platform risk control,
- publish command failure,
- read-back failure,
- image count/order/path mismatch.

## Topic Directory

Use:

`03-内容制作/小红书/YYYY-MM-DD-主题名/`

Required files:

- `资料核验.md`
- `小红书发布包.md`
- numbered PNG images: `01-...png` through at least `08-...png`
- `publish-config.json`
- `发布图-jpg/`
- `发布记录.md` after verified publishing

## Publish Package

`小红书发布包.md` should include:

- topic id,
- theme,
- content positioning,
- verified facts,
- recommended title,
- backup titles,
- cover title,
- 8-page structure,
- visual master,
- page-by-page content,
- body text,
- tags,
- first comment,
- posting time suggestion,
- pre-publish checks.

## Visual Style

Current default:

- white/image-first,
- white background,
- black text,
- small red labels,
- sparse fluorescent-green handwritten accents,
- editorial feel,
- comfortable whitespace,
- few boxes,
- no cheap template feel.

Do not use script-drawn placeholder images as formal Xiaohongshu artwork.
