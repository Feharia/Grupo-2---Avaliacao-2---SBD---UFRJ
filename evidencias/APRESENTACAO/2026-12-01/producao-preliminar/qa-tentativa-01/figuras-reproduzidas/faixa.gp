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
set output "faixa.pdf"
set logscale x 10
set xrange [100:20000]
set yrange [0.5:2.5]
set ytics ("Baixa (1%%)" 1,"Alta (50%%)" 2)
set xtics ("100" 100,"1 000" 1000,"10 000" 10000)
set xlabel "Transferências (blocos/operação; escala log10)"
plot "faixa.tsv" using 2:1 with points pt 7 ps 1.3 lc rgb "#244D68" title "Scan", \
     "faixa.tsv" using 3:1 with points pt 5 ps 1.3 lc rgb "#687781" title "B+ secundária", \
     "faixa.tsv" using 2:1:(sprintf("%.0f",$2)) with labels offset char 0,1.2 tc rgb "#244D68" notitle, \
     "faixa.tsv" using 3:1:(sprintf("%.0f",$3)) with labels offset char 0,-1.2 tc rgb "#526471" notitle
