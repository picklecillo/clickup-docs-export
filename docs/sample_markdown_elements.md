# Markdown Elements Showcase

## 1. Headings

# Heading Level 1

## Heading Level 2

### Heading Level 3

#### Heading Level 4

##### Heading Level 5

###### Heading Level 6

---

## 2. Paragraphs and Line Breaks

This is a paragraph with regular text. It will be displayed in a single block of text.

This is a second paragraph, created by leaving an empty line between the previous paragraph.

Line 1  
Line 2 (Note the two spaces at the end of Line 1 for a line break.)

---

## 3. Bold and Italic

**This text is bold**

__This is another bold text example__

*This text is italic*

_This is another italic text example_

***This text is bold and italic***

___This is another bold and italic text example___

---

## 4. Lists

### Unordered List
- Item 1
- Item 2
  - Sub-item 2.1
  - Sub-item 2.2
- Item 3

### Ordered List
1. First item
2. Second item
   1. Sub-item 2.1
   2. Sub-item 2.2
3. Third item

### Task List
- [x] Task 1 (completed)
- [ ] Task 2 (incomplete)
- [ ] Task 3 (incomplete)

---

## 5. Links and Images

### Links

[OpenAI](https://www.openai.com)  
[GitHub](https://www.github.com)

### Images

![Placeholder Image](https://placehold.co/150x150)

You can also link to an image with a title:  
![Placeholder Image with Title](https://placehold.co/150x150 "This is a placeholder image")

---

## 6. Blockquotes

> This is a blockquote. It is used to highlight or quote text from another source.
> 
> > Nested blockquote example.

Another blockquote example without nesting.

---

## 7. Code

### Inline Code

Use the `print()` function in Python.

### Code Block

```python
def hello_world():
    print("Hello, World!")
```

### Fenced Code Block (with syntax highlighting)

```javascript
function greet() {
    console.log("Hello, world!");
}
```

---

## 8. Horizontal Rules

Here is a horizontal rule:

---

It creates a visible line across the page.

Another example:

___

You can also use three asterisks:

***

---

## 9. Tables

| Header 1 | Header 2 | Header 3 |
|----------|----------|----------|
| Row 1, Col 1 | Row 1, Col 2 | Row 1, Col 3 |
| Row 2, Col 1 | Row 2, Col 2 | Row 2, Col 3 |
| Row 3, Col 1 | Row 3, Col 2 | Row 3, Col 3 |

### Table with Alignment

| Left Aligned | Center Aligned | Right Aligned |
|:-------------|:--------------:|--------------:|
| Left         | Center         | Right         |
| Align        | Align          | Align         |

---

## 10. Escapes and Special Characters

### Escape Characters

To display special characters without Markdown interpretation, use the backslash (`\`).

For example:

\*This text is not italic\*

\# This is not a heading

\! This is not an image

\`This is not code\`

You can also use the escape character to display backticks:

\```
This is code, but it's escaped.
\```

---

## 11. Footnotes

Here's a simple footnote[^1].

A second paragraph with another footnote[^2].

[^1]: This is the content of the first footnote.
[^2]: This is the content of the second footnote.

---

## 12. Advanced Features

### Nested Lists and Links

- First item
  - [Nested Link](https://www.example.com)
  - Another nested item
    - Item 2.1

### Math Expressions

Inline math: \( E = mc^2 \)

Block math:
$$
\int_{a}^{b} f(x) \, dx = F(b) - F(a)
$$

### Emoji

Use emojis like :smile:, :thumbsup:, :heart: to add fun elements to your markdown!

:rocket: :star2: :fire:

---

## 13. Meta and YAML Front Matter

```yaml
---
title: "Markdown Elements Showcase"
author: "Your Name"
date: "2025-01-01"
---
```

This is a markdown file with YAML front matter.
```
