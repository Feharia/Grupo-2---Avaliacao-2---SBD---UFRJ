set encoding utf8
set datafile separator "\t"
set terminal pdfcairo enhanced color size 5.7in,2.5in font "Latin Modern Sans,16"
set border 1 lc rgb "#425868"
set tics nomirror textcolor rgb "#253B4A"
set xtics font ",14"
set ytics font ",15"
set lmargin 13
set rmargin 4
set tmargin 2
set bmargin 3.5
set key outside top center horizontal font ",14"
set grid xtics lc rgb "#DFE5EA"
set terminal pdfcairo enhanced color size 6.6in,2.5in font "Latin Modern Sans,15"
set output "memoria.pdf"
set multiplot layout 1,2 margins 0.13,0.96,0.25,0.78 spacing 0.10,0.05
set xrange [1:9]
set yrange [0:3500]
set xtics (2,4,8)
set ytics ("0" 0,"1 000" 1000,"2 000" 2000,"3 000" 3000) font ",13"
set xlabel "Reserva M (páginas)"
set ylabel "Leituras / lote" offset 0.5,0
set key at screen 0.52,0.98 center top horizontal font ",13" samplen 1.3 spacing 0.8
set label 1 "LRU" at graph 0.5,1.07 center font ",16"
plot "memoria.tsv" using 1:2 with linespoints pt 7 lw 2 ps 1 lc rgb "#244D68" title "B+", \
     "memoria.tsv" using 1:3 with linespoints pt 5 lw 2 ps 1 lc rgb "#687781" title "Hash"
unset ylabel
unset key
set label 1 "MRU" at graph 0.5,1.07 center font ",16"
plot "memoria.tsv" using 1:4 with linespoints pt 7 lw 2 ps 1 lc rgb "#244D68" title "B+", \
     "memoria.tsv" using 1:5 with linespoints pt 5 lw 2 ps 1 lc rgb "#687781" title "Hash"
unset multiplot
