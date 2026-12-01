reset
set encoding utf8
set terminal pdfcairo enhanced color size 6.2992in,3.1496in font "Latin Modern Roman,9.5"
set output "h-custos.pdf"
set datafile separator "\t"
set border 3
set tics nomirror
set logscale x
set xrange [250:200000]
set yrange [4.6:-0.6]
set grid xtics lc rgb "#dddddd"
set lmargin at screen 0.34
set rmargin at screen 0.97
set bmargin at screen 0.25
set tmargin at screen 0.96
set xlabel "Transferências por operação (lote de 1000 em DRE)"
set key at screen 0.56,0.03 center bottom horizontal
plot "h-dados.tsv" every ::1 using 2:4:yticlabels(1) with points pt 7 ps 0.8 lc rgb "#0072B2" title "Referência", \
     "h-dados.tsv" every ::1 using 3:4 with points pt 5 ps 0.8 lc rgb "#D55E00" title "Candidato"
unset output
