set encoding utf8
set terminal pdfcairo enhanced color size 5.3in,1.85in font "Latin Modern Sans,13"
set lmargin 11
set rmargin 1
set tmargin 2
set bmargin 3
set key outside top center horizontal font ",11"
set logscale x
set grid xtics lc rgb "#dddddd"
set border 1
set tics nomirror
set xlabel "Transferências (blocos/op.)" font ",12" offset 0,0.5
set output "faixa.pdf"
set xrange [100:20000]
set yrange [0.5:2.5]
set ytics ("Baixa (1%%)" 1, "Alta (50%%)" 2)
set xtics ("200" 200, "1000" 1000, "10000" 10000)
plot "faixa.tsv" using 2:($1-0.08) with points pt 7 ps 1.25 lc rgb "#21618c" title "Scan", \
     "faixa.tsv" using 3:($1+0.08) with points pt 5 ps 1.25 lc rgb "#c05a11" title "B+ secundária"
