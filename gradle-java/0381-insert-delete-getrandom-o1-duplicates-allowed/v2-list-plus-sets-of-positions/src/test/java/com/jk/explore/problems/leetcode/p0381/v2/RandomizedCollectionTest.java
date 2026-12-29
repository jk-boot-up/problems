package com.jk.explore.problems.leetcode.p0381.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RandomizedCollectionTest {

    @Test
    void examples() {
        RandomizedCollection c = new RandomizedCollection();
        assertTrue(c.insert(1));
        assertFalse(c.insert(1));
        assertTrue(c.insert(2));
        int ones = 0;
        for (int i = 0; i < 3000; i++) if (c.getRandom() == 1) ones++;
        assertTrue(ones > 1700 && ones < 2300);
        assertTrue(c.remove(1));
        assertTrue(c.remove(1));
        assertFalse(c.remove(1));
        assertEquals(2, c.getRandom());
        assertTrue(c.insert(1));
        assertTrue(c.remove(2));
        assertEquals(1, c.getRandom());
    }
}
