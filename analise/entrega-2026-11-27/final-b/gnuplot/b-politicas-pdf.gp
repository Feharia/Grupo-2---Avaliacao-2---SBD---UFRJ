reset
set encoding utf8
set terminal pdfcairo enhanced color size 6.2992125984in,3.7795275591in font "Latin Modern Roman,9.5"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/figuras/b-politicas.pdf"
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
set xrange [-1.9:.7]
set yrange [.4:6.6]
set key off
set ytics ("BNL: Aluno–Detalhes" 6, "BNL: Inscrição–Aluno" 5, "BNL: Aluno–Inscrição" 4, "DRE: Heap" 3, "CPF: Heap" 2, "CPF: Hash secundário" 1)
set arrow from 0,.4 to 0,6.6 nohead lc rgb "#555555" dt 2
set xlabel "Variação MRU frente a LRU (%)"
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/frente-b-experimentacao/analise/entrega-2026-11-27/final-b/dados/politicas.tsv" using 3:2:4:5 with xerrorbars pt 7 lc rgb "#0072B2" notitle
unset output
