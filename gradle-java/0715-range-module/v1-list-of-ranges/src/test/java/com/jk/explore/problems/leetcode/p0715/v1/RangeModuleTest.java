package com.jk.explore.problems.leetcode.p0715.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class RangeModuleTest {

    @Test
    void examples() {
        RangeModule m = new RangeModule();
        m.addRange(10, 20);
        m.removeRange(14, 16);
        assertTrue(m.queryRange(10, 14));
        assertFalse(m.queryRange(13, 15));
        assertTrue(m.queryRange(16, 17));
        m.addRange(14, 16);
        assertTrue(m.queryRange(10, 20));
        m.addRange(30, 40);
        m.addRange(15, 35);
        assertTrue(m.queryRange(10, 40));
        m.removeRange(5, 12);
        assertFalse(m.queryRange(11, 13));
        assertTrue(m.queryRange(12, 40));
        m.removeRange(1, 100);
        assertFalse(m.queryRange(20, 21));
    }
}
