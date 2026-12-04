# vntu-report-styles

LaTeX styles for VNTU reports that follow DSTU 3008:2015. Build with `xelatex`
or `lualatex`.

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
| Table of contents | Centred `ЗМІСТ`, plain entries with dot leaders, appendices as `Додаток А Назва` |

List letters skip `ґ`, `є`, `з`, `і`, `ї`, `й`, `о`, `ч` and `ь`, so `ж)` is followed by `и)`.

## Usage

```latex
\documentclass[a4paper]{article}
\usepackage{vntu-report}

\begin{document}
\makeOOPtitle{3}{Topic title}  % or \makeSUBDtitle, or \makeVNTUtitle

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

Sections are numbered automatically, so do not type the number into
`\section{...}`. Figures, tables, listings and formulas are numbered within a
section (`1.1`); in appendices they take the appendix letter (`А.1`).

Title-page details are changed like this:

```latex
\studentgroup{2АКІТР-25б}
\studentname{Name Surname}
```

## Table of contents

`\tableofcontents` lists numbered sections, subsections and points. Unnumbered
structural elements are added with `\structsection`; the optional argument is
the entry text, since the standard sets entries in sentence case:

```latex
\tableofcontents
\newpage

\structsection[Вступ]{ВСТУП}
\section{Мета роботи}
\structsection[Висновки]{ВИСНОВКИ}
```
