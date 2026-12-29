package com.jk.explore.problems.leetcode.p0895.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class FreqStackTest {

    @Test
    void examples() {
        FreqStack s = new FreqStack();
        for (int x : new int[]{5, 7, 5, 7, 4, 5}) s.push(x);
        assertEquals(5, s.pop());
        assertEquals(7, s.pop());
        assertEquals(5, s.pop());
        assertEquals(4, s.pop());
        s.push(7);
        assertEquals(7, s.pop());
        assertEquals(7, s.pop());
        assertEquals(5, s.pop());
    }
}
