% UTF-8 numeric review bibliography. Order follows the first occurrence of \cite.
% The optional "shortauthor" field preserves approved initials and Chinese names.
ENTRY
 { address author booktitle date doi howpublished institution journal
   langid month note number pages publisher shortauthor title type
   url urldate volume year }
 { } { }
FUNCTION {put} { duplicate$ empty$ { pop$ } { write$ } if$ }
FUNCTION {begin.bib}
{ "\begin{thebibliography}{999}" write$ newline$ "\reviewbibspacing" write$ newline$ }
FUNCTION {end.bib}
{ newline$ "\end{thebibliography}" write$ newline$ }
FUNCTION {entry}
{ newline$ "\bibitem{" write$ cite$ write$ "}" write$ newline$
  shortauthor empty$ { author put } { shortauthor write$ } if$
  ". " write$ title put }
FUNCTION {datepart}
{ year empty$ 'skip$ { ", " write$ year write$ } if$
  volume empty$ 'skip$ { ", " write$ volume write$
    number empty$ 'skip$ { "(" write$ number write$ ")" write$ } if$ } if$
  pages empty$ 'skip$ { ": " write$ pages write$ } if$
  "." write$ }
FUNCTION {links}
{ doi empty$
  { url empty$ 'skip$ { " \url{" write$ url write$ "}." write$ } if$ }
  { " \ReviewDOI{" write$ doi write$ "}." write$ } if$
  newline$ }
FUNCTION {article} { entry "[J]. " write$ journal put datepart links }
FUNCTION {inproceedings} { entry "[C]. " write$ booktitle put datepart links }
FUNCTION {conference} { inproceedings }
FUNCTION {techreport}
{ entry number empty$ 'skip$ { "：" write$ number write$ } if$
  "[R]. " write$
  address empty$ 'skip$ { address write$ ": " write$ } if$
  institution put ", " write$
  year empty$ { "[出版年不详]" write$ } { year write$ } if$
  "." write$ links }
FUNCTION {online}
{ entry "[EB/OL]." write$
  date empty$
  { year empty$ 'skip$ { " " write$ year write$ "." write$ } if$ " " write$ }
  { " (" write$ date write$ ")" write$ } if$
  urldate empty$ 'skip$ { "[" write$ urldate write$ "]." write$ } if$ links }
FUNCTION {misc}
{ url empty$ { entry "[Z]. " write$ howpublished put datepart links } { online } if$ }
FUNCTION {book} { entry "[M]. " write$ publisher put datepart links }
FUNCTION {default.type} { misc }
READ
EXECUTE {begin.bib}
ITERATE {call.type$}
EXECUTE {end.bib}
