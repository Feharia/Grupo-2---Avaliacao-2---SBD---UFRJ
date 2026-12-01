reset
set encoding utf8
set datafile separator "\t"
set terminal svg size 1800,1100 dynamic noenhanced font "DejaVu Sans,13"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/figuras/08_estimado_medido.svg"
set border 3
set grid ytics lc rgb "#dddddd"
set tics nomirror
set format y "%g"
set multiplot layout 1,1 margins 0.10,0.98,0.19,0.84 spacing 0.12,0.17 title "Estimado × medido — todas as 168 combinações" font ",17"
set label 100 "Cada ponto é uma combinação; há sobreposições; LRU e MRU incluídos | SHA d95acc6" at screen 0.015,0.015 front font ",10"
set title "Diagrama de paridade; eixos logarítmicos"
set logscale xy
set xrange [5:1000000]
set yrange [5:1000000]
set xlabel "Medido (blocos transferidos)"
set ylabel "Estimado (blocos)"
set key inside top left horizontal
set xtics norotate
plot x title "Estimado = medido" lc rgb "#777777" dt 2, "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/estimativa-0.tsv" using 1:2 title "Faixa" with points pt 4 ps .8 lc rgb "#2678ad", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/estimativa-1.tsv" using 1:2 title "Igualdade UNIQUE" with points pt 5 ps .8 lc rgb "#803a9d", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/estimativa-2.tsv" using 1:2 title "Junção: BNL" with points pt 6 ps .8 lc rgb "#cf6a18", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/estimativa-3.tsv" using 1:2 title "Junção: Partition-Hash" with points pt 7 ps .8 lc rgb "#0a7f62", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/estimativa-4.tsv" using 1:2 title "Junção: Sort-Merge" with points pt 8 ps .8 lc rgb "#b8475d"

unset multiplot
unset output
