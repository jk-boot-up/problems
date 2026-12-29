package com.jk.explore.problems.leetcode.p2276.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountIntervalsTest {

    @Test
    void examples() {
        CountIntervals c = new CountIntervals();
        assertEquals(0, c.count());
        c.add(2, 3);
        c.add(7, 10);
        assertEquals(6, c.count());
        c.add(5, 8);
        assertEquals(8, c.count());
        c.add(1, 20);
        assertEquals(20, c.count());
        c.add(4, 5);
        assertEquals(20, c.count());
        c.add(1000000000, 1000000000);
        assertEquals(21, c.count());
    }
}
