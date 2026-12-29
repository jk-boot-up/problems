package com.jk.explore.problems.leetcode.p0432.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class AllOneTest {

    @Test
    void examples() {
        AllOne a = new AllOne();
        assertEquals("", a.getMaxKey());
        a.inc("hello");
        a.inc("hello");
        assertEquals("hello", a.getMaxKey());
        assertEquals("hello", a.getMinKey());
        a.inc("leet");
        assertEquals("hello", a.getMaxKey());
        assertEquals("leet", a.getMinKey());
        a.dec("leet");
        assertEquals("hello", a.getMinKey());
        a.inc("x");
        a.inc("x");
        a.inc("x");
        a.dec("hello");
        assertEquals("x", a.getMaxKey());
        assertEquals("hello", a.getMinKey());
        a.dec("hello");
        a.dec("x");
        assertEquals("x", a.getMinKey());
    }
}
