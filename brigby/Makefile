TARGET = brigby
TEX = $(TARGET).tex
PDF = $(TARGET).pdf

all: $(PDF)

$(PDF): $(TEX)
	pdflatex -interaction=nonstopmode $(TEX)
	pdflatex -interaction=nonstopmode $(TEX)

clean:
	rm -f *.aux *.log *.out *.toc *.swp missfont.log

fclean: clean
	rm -f $(PDF)

re: fclean all

.PHONY: all clean fclean re
