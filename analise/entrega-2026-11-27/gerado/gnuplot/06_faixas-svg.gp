reset
set encoding utf8
set datafile separator "\t"
set terminal svg size 1800,1100 dynamic noenhanced font "DejaVu Sans,13"
set output "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/figuras/06_faixas.svg"
set border 3
set grid ytics lc rgb "#dddddd"
set tics nomirror
set format y "%g"
set multiplot layout 2,2 margins 0.10,0.98,0.19,0.84 spacing 0.12,0.17 title "Faixas em NOT UNIQUE — baixa e alta seletividade" font ",17"
set label 100 "Medianas; seletividades efetivas em constantes.csv; eixo Y logarítmico | SHA d95acc6" at screen 0.015,0.015 front font ",10"
set title "CR — LRU"
set logscale y
set yrange [1:*]
set autoscale x
set style data histograms
set style histogram clustered gap 1
set style fill solid 0.85 border -1
set boxwidth 0.85
set offsets graph 0,graph 0,graph .15,graph 0
set xtics rotate by -12
set key inside top left horizontal
set ylabel "Blocos transferidos (leituras + escritas)"
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/faixa-cr-LRU.tsv" using 2:xtic(1) title columnhead(2) lc rgb "#2678ad", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/faixa-cr-LRU.tsv" using 3:xtic(1) title columnhead(3) lc rgb "#e09025"

set title "CR — MRU"
set logscale y
set yrange [1:*]
set autoscale x
set style data histograms
set style histogram clustered gap 1
set style fill solid 0.85 border -1
set boxwidth 0.85
set offsets graph 0,graph 0,graph .15,graph 0
set xtics rotate by -12
set key inside top left horizontal
set ylabel "Blocos transferidos (leituras + escritas)"
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/faixa-cr-MRU.tsv" using 2:xtic(1) title columnhead(2) lc rgb "#2678ad", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/faixa-cr-MRU.tsv" using 3:xtic(1) title columnhead(3) lc rgb "#e09025"

set title "CURSO — LRU"
set logscale y
set yrange [1:*]
set autoscale x
set style data histograms
set style histogram clustered gap 1
set style fill solid 0.85 border -1
set boxwidth 0.85
set offsets graph 0,graph 0,graph .15,graph 0
set xtics rotate by -12
set key inside top left horizontal
set ylabel "Blocos transferidos (leituras + escritas)"
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/faixa-curso-LRU.tsv" using 2:xtic(1) title columnhead(2) lc rgb "#2678ad", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/faixa-curso-LRU.tsv" using 3:xtic(1) title columnhead(3) lc rgb "#e09025"

set title "CURSO — MRU"
set logscale y
set yrange [1:*]
set autoscale x
set style data histograms
set style histogram clustered gap 1
set style fill solid 0.85 border -1
set boxwidth 0.85
set offsets graph 0,graph 0,graph .15,graph 0
set xtics rotate by -12
set key inside top left horizontal
set ylabel "Blocos transferidos (leituras + escritas)"
plot "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/faixa-curso-MRU.tsv" using 2:xtic(1) title columnhead(2) lc rgb "#2678ad", "/home/carlos/Documentos/UFRJ/cbd/sistema-banco-dados/analise-experimental-entrega/analise/entrega-2026-11-27/gerado/gnuplot/faixa-curso-MRU.tsv" using 3:xtic(1) title columnhead(3) lc rgb "#e09025"

unset multiplot
unset output
