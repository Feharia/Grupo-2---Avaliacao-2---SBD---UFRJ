reset
set encoding utf8
set terminal pdfcairo enhanced color size 6.2992125984in,5.3543307087in font "Latin Modern Roman,9.5"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/figuras/b-modelos.pdf"
set datafile separator "\t"
set border 3
set tics nomirror
set decimalsign ","
set grid xtics lc rgb "#dddddd"
set lmargin at screen 0.30
set rmargin at screen 0.97
set tmargin at screen 0.94
set bmargin at screen 0.20
set key at screen 0.5,0.03 center bottom horizontal width 2 samplen 1.2
set pointsize 0.8
set lmargin at screen .18
set rmargin at screen .86
set tmargin at screen .96
set bmargin at screen .25
set logscale xy
set xrange [8:500000]
set yrange [8:500000]
set format xy "10^{%L}"
set size ratio 1
set ytics autofreq
set key maxrows 3
set xlabel "Medido (blocos; escala log)"
set ylabel "Estimado (blocos; escala log)"
plot x with lines lc rgb "#777777" dt 2 notitle, "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/paridade-0.tsv" using 1:2 with points pt 5 ps .55 lc rgb "#0072B2" title "BNL", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/paridade-1.tsv" using 1:2 with points pt 9 ps .55 lc rgb "#D55E00" title "Sort-Merge", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/paridade-2.tsv" using 1:2 with points pt 7 ps .55 lc rgb "#009E73" title "Partition-Hash", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/paridade-3.tsv" using 1:2 with points pt 13 ps .55 lc rgb "#CC79A7" title "Pontual: lote", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/paridade-4.tsv" using 1:2 with points pt 11 ps .55 lc rgb "#555555" title "Faixa"
unset output
