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
set output "juncao.pdf"
set logscale x 10
set xrange [1000:250000]
set yrange [0.5:3.5]
set ytics ("Heap/Heap" 1,"B+/B+" 2,"Hash/Hash" 3)
set xtics ("1 000" 1000,"10 000" 10000,"100 000" 100000)
set xlabel "Transferências (blocos/operação; escala log10)"
plot "juncao.tsv" using 2:($1-0.16) with points pt 7 ps 1.3 lc rgb "#244D68" title "BNL", \
     "juncao.tsv" using 3:1 with points pt 5 ps 1.3 lc rgb "#687781" title "Sort-Merge", \
     "juncao.tsv" using 4:($1+0.16) with points pt 9 ps 1.4 lc rgb "#237D91" title "Partition-Hash"
