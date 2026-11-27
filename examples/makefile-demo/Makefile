# Small Makefile that uses every idea from Chapter 7:
# variables, wildcard/patsubst, a pattern rule, automatic variables, .PHONY.
# Try: make; make (nothing to do); touch f.c; make (only f.o rebuilt); make show; make clean

CC      = gcc
CFLAGS ?= -g -Wall
SRCS   := $(wildcard *.c)
OBJS   := $(patsubst %.c,%.o,$(SRCS))

app: $(OBJS)
	$(CC) -o $@ $^

%.o: %.c
	$(CC) $(CFLAGS) -c $< -o $@

show:
	@echo "SRCS=$(SRCS)  OBJS=$(OBJS)  short form=$(SRCS:.c=.o)"
	@echo "notdir=$(notdir src/a.c) dir=$(dir src/a.c) basename=$(basename a.c b.c)"

.PHONY: clean show
clean:
	-rm -f *.o app
