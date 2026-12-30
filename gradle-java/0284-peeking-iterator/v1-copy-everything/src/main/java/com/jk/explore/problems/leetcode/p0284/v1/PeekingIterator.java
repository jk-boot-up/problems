package com.jk.explore.problems.leetcode.p0284.v1;

import java.util.ArrayList;
import java.util.Iterator;
import java.util.List;
import java.util.NoSuchElementException;

public class PeekingIterator {

    private final List<Integer> values = new ArrayList<>();
    private int position;

    public PeekingIterator(Iterator<Integer> iterator) {
        while (iterator.hasNext()) values.add(iterator.next());
    }

    public Integer peek() {
        if (!hasNext()) throw new NoSuchElementException();
        return values.get(position);
    }

    public Integer next() {
        Integer value = peek();
        position++;
        return value;
    }

    public boolean hasNext() {
        return position < values.size();
    }
}
