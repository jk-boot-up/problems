package com.jk.explore.problems.leetcode.p0460.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LFUCacheTest {

    @Test
    void examples() {
        LFUCache c = new LFUCache(2);
        c.put(1, 1);
        c.put(2, 2);
        assertEquals(1, c.get(1));
        c.put(3, 3);
        assertEquals(-1, c.get(2));
        assertEquals(3, c.get(3));
        c.put(4, 4);
        assertEquals(-1, c.get(1));
        assertEquals(3, c.get(3));
        assertEquals(4, c.get(4));
        LFUCache one = new LFUCache(1);
        one.put(5, 1);
        one.put(5, 2);
        assertEquals(2, one.get(5));
        one.put(6, 9);
        assertEquals(-1, one.get(5));
    }
}
