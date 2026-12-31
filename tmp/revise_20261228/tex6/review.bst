% UTF-8. Numeric entries ordered by first occurrence.
% shortauthor stores validated initials. Full authors remain in the .bib file.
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
  ". " write$
  url empty$ { title put }
    { "\href{" write$ url write$ "}{" write$ title put "}" write$ } if$
  title add.period$ title = { " " write$ } { ". " write$ } if$ }
FUNCTION {and} { 'skip$ { pop$ #0 } if$ }
FUNCTION {datepart}
{ volume empty$ 'skip$ { " \textbf{" write$ volume write$ "}" write$ } if$
  pages empty$ 'skip$ { ", " write$ pages write$ } if$
  volume empty$ pages empty$ and
  { ". Advance online publication" write$ } 'skip$ if$
  year empty$ 'skip$ { " (" write$ year write$ ")" write$ } if$
  "." write$
  volume empty$ pages empty$ and
  { doi empty$ 'skip$ { " \url{https://doi.org/" write$ doi write$ "}." write$ } if$ } 'skip$ if$
  newline$ }
FUNCTION {article} { entry "\textit{" write$ journal put "}" write$ datepart }
FUNCTION {inproceedings} { entry "In \textit{" write$ booktitle put "}" write$ datepart }
FUNCTION {conference} { inproceedings }
FUNCTION {online}
{ entry date empty$
  { year empty$ 'skip$ { year write$ ". " write$ } if$ }
  { date write$ ". " write$ } if$
  urldate empty$ 'skip$ { "Accessed " write$ urldate write$ "." write$ } if$ newline$ }
FUNCTION {misc} { online }
FUNCTION {book} { entry publisher put datepart }
FUNCTION {default.type} { misc }
READ
EXECUTE {begin.bib}
ITERATE {call.type$}
EXECUTE {end.bib}
