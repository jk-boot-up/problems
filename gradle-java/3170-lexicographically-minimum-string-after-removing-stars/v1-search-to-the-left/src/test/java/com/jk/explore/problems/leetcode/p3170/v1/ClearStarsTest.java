package com.jk.explore.problems.leetcode.p3170.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ClearStarsTest {

    private final ClearStars solution = new ClearStars();

    @Test
    void examples() {
        assertEquals("aab", solution.clearStars("aaba*"));
        assertEquals("abc", solution.clearStars("abc"));
        assertEquals("", solution.clearStars("de**"));
        assertEquals("bcd", solution.clearStars("bacda**"));
    }
}
