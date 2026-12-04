# vntu-report-styles

LaTeX-стилі для звітів ВНТУ за вимогами ДСТУ 3008:2015. Збирати потрібно
`xelatex` або `lualatex`.

- `vntu-report.sty` — основний стиль.
- `oop-report.sty` — псевдонім `vntu-report` для старих документів.

## Що задано

| Вимога | Значення |
| --- | --- |
| Шрифт тексту | Times New Roman 14 pt (запасні: Liberation Serif, TeX Gyre Termes) |
| Поля | верхнє й нижнє 20 мм, ліве 30 мм, праве 10 мм |
| Міжрядковий інтервал | 1,5, вирівнювання за шириною, абзацний відступ 1,25 см |
| Код | Courier New 12 pt, одинарний інтервал, вирівнювання за лівим краєм |
| Клітинки таблиць | 12 pt, одинарний інтервал |
| Підписи | «Рисунок 1.2 – Назва», «Таблиця 1.2 – Назва», «Лістинг 1.2 – Назва» |
| Переліки | а), б), в) → 1), 2) → «–», кожен рівень зсунуто на 1,25 см |

Літери в переліках — без ґ, є, з, і, ї, й, о, ч, ь, тому після «ж)» іде «и)».

## Використання

```latex
\documentclass[a4paper]{article}
\usepackage{vntu-report}

\begin{document}
\makeOOPtitle{3}{Назва теми}   % або \makeSUBDtitle, або \makeVNTUtitle

\section{Мета роботи}          % 1 Мета роботи
\subsection{Підрозділ}         % 1.1 Підрозділ
\section*{ВИСНОВКИ}            % без номера

Опис коду наведено у лістингу~\ref{lst:main}.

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
\section{Код програми}         % ДОДАТОК А, рисунки та таблиці — А.1, А.2
\end{document}
```

Нумерація розділів автоматична: не пишіть номер у `\section{...}` вручну.
Рисунки, таблиці, лістинги й формули нумеруються в межах розділу (`1.1`),
а в додатках — з літерою (`А.1`).

Дані на титульній сторінці змінюються так:

```latex
\studentgroup{2АКІТР-25б}
\studentname{Ім'я Прізвище}
```
