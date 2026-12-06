# vntu-report-styles

LaTeX styles for VNTU reports that follow DSTU 3008:2015. Build with `xelatex` or `lualatex`.

![VNTU report title page with emblem in Overleaf](docs/images/overleaf-demo.png)

## What it sets

| Requirement | Value |
| --- | --- |
| Body font | `Times New Roman` 14 pt (fallbacks: `Liberation Serif`, `TeX Gyre Termes`) |
| Margins | top and bottom `20 mm`, left `30 mm`, right `10 mm` |
| Line spacing | `1.5`, justified text, paragraph indent `1.25 cm` |
| Code | `Courier New` 12 pt, single spacing, left-aligned |
| Table cells | 12 pt, single spacing |
| Captions | `Рисунок 1.2 – Назва`, `Таблиця 1.2 – Назва`, `Лістинг 1.2 – Назва` |
| Lists | `а)`, `б)`, `в)` → `1)`, `2)` → `–`, each level indented a further `1.25 cm` |
| Table of contents | Structural heading `ЗМІСТ`, plain entries with dot leaders; appendix grouping is optional |

List letters skip `ґ`, `є`, `з`, `і`, `ї`, `й`, `о`, `ч` and `ь`, so `ж)` is followed by `и)`.

The style was created following these formatting requirements: [Вимоги до оформлення звітів з практичних занять](https://www.scribd.com/document/646835494/%D0%92%D0%B8%D0%BC%D0%BE%D0%B3%D0%B8-%D0%B4%D0%BE-%D0%BE%D1%84%D0%BE%D1%80%D0%BC%D0%BB%D0%B5%D0%BD%D0%BD%D1%8F-%D0%B7%D0%B2%D1%96%D1%82%D1%96%D0%B2).

## Example

[`examples/sorting-lab`](examples/sorting-lab) is a complete lab report set with this style: title page, table of contents, numbered sections, a list, a figure, a formula, a table, listings and an appendix. The built PDF is [`main.pdf`](examples/sorting-lab/main.pdf).

| Title page | Table of contents |
| --- | --- |
| <img src="docs/images/title.png" alt="Title page of the example report" width="380"> | <img src="docs/images/contents.png" alt="Table of contents of the example report" width="380"> |
| **Text, list, figure and formula** | **Table, listings and appendix** |
| <img src="docs/images/text.png" alt="Page with headings, a list, a figure and a formula" width="380"> | <img src="docs/images/code.png" alt="Page with a listing, a table, the conclusions and an appendix" width="380"> |

`make screenshots` rebuilds the PDF and the images; it needs `xelatex`, `latexmk` and `pdftoppm`. The images here were built with the Liberation Serif fallback, so they match the layout of Times New Roman but not its glyph shapes.

## Usage

```latex
\documentclass[a4paper]{article}
\usepackage{vntu-report}
\reportheader{Назва університету\\Факультет\\Кафедра}
\reportplaceyear{Місто — рік}

\begin{document}
\makeVNTUtitle{Практична робота}{3}{Назва дисципліни}%
  {Тема роботи}{Посада викладача}{Ім’я та прізвище}

\section{Мета роботи}          % 1 Мета роботи
\subsection{Підрозділ}         % 1.1 Підрозділ
\section*{ВИСНОВКИ}            % unnumbered

The code is shown in listing~\ref{lst:main}.

\begin{listing}
\caption{Програмний код функції}\label{lst:main}
\begin{verbatim}
int main() { return 0; }
\end{verbatim}
\end{listing}

\begin{figure}[H]
\includegraphics[width=0.6\textwidth]{scheme}
\caption{Схема алгоритму}
\end{figure}

\appendix
\section{Код програми}         % ДОДАТОК А; figures and tables become А.1, А.2
\end{document}
```

For a department method that requires a separate divider before the appendices, enable the optional centered `ДОДАТКИ` page:

```latex
\usepackage[appendix-divider]{vntu-report}
```

By default, neither a divider page nor appendix grouping is added to the table of contents. This option adds the page and the grouping together; it does not change page breaks between individual appendices.

Sections are numbered automatically, so do not type the number into `\section{...}`. Figures, tables, listings and formulas are numbered within a section (`1.1`); in appendices they take the appendix letter (`А.1`).

### Section headings

Numbered sections and structural headings (including the contents title) default to bold uppercase with a 1.25 cm paragraph indent. Centering is also permitted. Write titles in their natural case so that contents entries and PDF bookmarks keep the original spelling. Start subsection and lower-level titles with a capital letter and omit the final period. [DSTU 3008:2015, clauses 7.1.20–7.1.21](https://itt-its.kpi.ua/wp-content/uploads/2023/10/dstu_3008-2015.pdf)

Configure the two alignments independently in the preamble. This example centers structural headings while keeping numbered sections indented:

```latex
\reportheadings{section-align=indent,structural-align=center}
```

Both alignments accept `indent` or `center`. For local formatting requirements, `case=as-written` preserves the supplied capitalization and `weight=normal` selects regular type. The defaults are `case=uppercase` and `weight=bold`. Appendix titles have their own format.

### Report title page

This variant without an emblem I made myself, since I haven't checked whether an emblem is allowed by department requirements (see [screenshot](docs/images/title.png)). Check your department’s guidelines before using `\makeVNTUemblemtitle`; if an emblem is not permitted, use `\makeVNTUtitle`.

Both `\makeVNTUtitle` and `\makeVNTUemblemtitle` use the settings shown in the usage example above. Set `\reportheader{...}` to the institution, faculty and department, using `\\` between lines. Set `\reportplaceyear{...}` to the full city and year line. Each field defaults to empty. When updating an existing report, add both commands to its preamble to retain both blocks.

#### Faculty and department

Instead of typing the header by hand, name the department and the style fills in the ministry, the university, the faculty and the department:

```latex
\reportdepartment{ksu}
```

This gives:

```text
Міністерство освіти і науки України
Вінницький національний технічний університет
Факультет інтелектуальних інформаційних технологій та автоматизації
Кафедра комп'ютерних систем управління
```

The key is the department id from [`data/structure.toml`](data/structure.toml) (`ksu`, `aiit`, `physics`, `philosophy`, ...). A department that has a Ukrainian abbreviation in that file also accepts it, in either case: `КСУ` and `ксу` both work. Which department to name depends on your university's requirements, which this project has not verified. A specialty can be shared by two departments and a discipline can belong to a third, so check the requirements or ask the teacher if unsure.

To leave the faculty line out, pass `faculty=false`. A department that is not under a faculty, such as `military`, never prints one.

```latex
\reportdepartment[faculty=false]{physics}
```

`\reportheader{...}` still works and can be combined with this command: whichever comes last in the preamble wins.

The names are read from [`data/structure.toml`](data/structure.toml) when the document is compiled, so no extra tools are needed. Keep the file in a `data` folder next to the document (on Overleaf as well), or in any folder LaTeX searches for input files. Without it `\reportdepartment` stops with an error that says so, while documents that only use `\reportheader` keep building.

The list was copied from the university website and may go out of date. To add or fix a department, edit `data/structure.toml`; there is nothing to regenerate. Add a `short` abbreviation to a department only when you are sure of it.

The file is read by a small reader built into the style, not by a full TOML parser, so keep to the format already used there: `[table]` and `[[table]]` headers, `key = "value"` lines, `aliases = ["a", "b"]` and comments on their own lines starting with `#`. A comment after a value, a quote inside a value or a value over several lines is not understood. Mistakes that the reader can detect stop the compilation with a message that names the problem: a missing id or name, an id or key used twice, an id that does not start with a letter or contains anything other than lowercase letters and digits, or a department that refers to an unknown faculty (this last one is reported only when that department is named in `\reportdepartment`).

#### Student details

Set the student details in the same preamble:

```latex
\studentgroup{2АКІТР-25б}
\studentname{Name Surname}
```

For a team report, call `\addreportauthor{group}{name}` once for each author in the preamble. Both report title commands print the authors in the order given, each with their own group. This list replaces the single-student details.

```latex
\addreportauthor{2АКІТР-25б}{Олена Коваль}
\addreportauthor{1АКІТР-25б}{Іван Петренко}
```

### Explanatory note title page

Use `\makeVNTUnotetitle` after `\begin{document}`. Supply the institution, work description, topic, document identifiers, author and approval details, and place and year in that order. Use `{}` for an unused field. Each block accepts line breaks and ordinary LaTeX text.

```latex
\makeVNTUnotetitle
  {Вінницький національний технічний університет\\Кафедра …}
  {до проєкту з дисципліни «…»}
  {на тему «…»}
  {Шифр документа …}
  {Виконав: …\\Керівник: …}
  {Вінниця — 2026}
```

### Total page count in an abstract

Use `\vntutotalpages` for the total number of pages in the compiled PDF, including the title page, inserted PDFs and appendices. For example:

```latex
Пояснювальна записка містить \vntutotalpages~с.
```

Build with `latexmk` or rerun LaTeX after pagination changes.

### Insert assignment pages and drawings from PDF

Use `\includetaskpdf` to fit an assignment on A4 pages with the report's running page numbers. Use `\includedrawingpdf` to retain each drawing's original page size, orientation and scale, including mixed-size PDF files.

```latex
\includetaskpdf[pages=1]{task/assignment.pdf}

% Inside an appendix, after its section heading
\includedrawingpdf[pages={1,3-5},page-number=true]{sheets/drawings.pdf}
```

Both commands include all pages by default. Use `pages={...}` to select individual pages or ranges in order. Every inserted page counts toward report pagination. Use `page-number=false` to hide the printed number on an assignment or `page-number=true` to print it on a drawing. On drawings, `number-right` (default `11mm`) and `number-top` (default `17mm`) position the number's right edge and baseline relative to the sheet's top-right corner.

### Tables spanning several pages

Use `longtable` directly in the document. After the caption row, pass the column count and column headings to `\vntutablehead`. Each following page repeats the headings beneath “Продовження таблиці” and the table number.

```latex
\begin{longtable}{|l|l|c|}
\caption{Перелік елементів}\label{tab:elements}\\
\vntutablehead{3}{Позначення & Найменування & Кількість}
R1 & Резистор & 1 \\ \hline
\end{longtable}
```

### Code listings from files

Use `\includelisting` to insert a source file as a numbered listing, so the code is not copied into the document. The caption, numbering and code formatting match the `listing` environment, and a long file continues on the next page.

```latex
Код наведено у лістингу~\ref{lst:sort}.

\includelisting[caption=Сортування обміном, label=lst:sort]{src/bubble_sort.c}

\includelisting[caption=Фрагмент функції, lines=12-30]{src/bubble_sort.c}
```

All keys are optional. `caption` sets the title and `label` the name for `\ref`. `lines` selects part of the file: `N` is a single line, `N-M` a range, `N-` runs to the end and `-M` starts at the first line. Without `caption` the code is inserted without a title or number. Tabs are expanded to four spaces and long lines are wrapped.

Use the `listing` environment from [Usage](#usage) for short code written in the document itself.

#### Page breaks in listings

Both forms behave the same way. By default a listing that fits on one page is never split: if it does not fit in the space left on the current page, it moves whole to the next page. A listing taller than a page cannot be kept in one piece, so it is allowed to break between pages and no code is cut off.

To allow page breaks in a single listing, pass `keep-together=false`. In the environment it is the optional argument; a float placement such as `[H]` is accepted and ignored:

```latex
\includelisting[caption=Великий файл, keep-together=false]{src/main.c}

\begin{listing}[keep-together=false]
\caption{Великий фрагмент}
\begin{verbatim}
...
\end{verbatim}
\end{listing}
```

To change the default for the whole report, put this in the preamble:

```latex
\reportlistings{keep-together=false}
```

## Table of contents

`\tableofcontents` lists numbered sections, subsections and points. Unnumbered structural elements are added with `\structsection`; the optional argument is the entry text, since the standard sets entries in sentence case:

```latex
\tableofcontents
\newpage

\structsection[Вступ]{ВСТУП}
\section{Мета роботи}
\structsection[Висновки]{ВИСНОВКИ}
```

## Contributing

Contributions are welcome and appreciated! Here's how you can contribute:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please make sure to update tests as appropriate and adhere to the existing coding style.

## License

This project is licensed under the CSSM Unlimited License v2.0 (CSSM-ULv2). See the [LICENSE](LICENSE) file for details.

## Acknowledgments

The emblem title page idea was inspired by [Автогенератор звітів для НУ "ЛП"](https://github.com/miliukhin/lpnu_doc_templates)
