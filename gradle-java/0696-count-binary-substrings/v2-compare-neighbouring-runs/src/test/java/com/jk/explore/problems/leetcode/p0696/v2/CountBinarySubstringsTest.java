package com.jk.explore.problems.leetcode.p0696.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountBinarySubstringsTest {

    private final CountBinarySubstrings solution = new CountBinarySubstrings();

    @Test
    void examples() {
        assertEquals(6, solution.countBinarySubstrings("00110011"));
        assertEquals(4, solution.countBinarySubstrings("10101"));
        assertEquals(0, solution.countBinarySubstrings("000"));
        assertEquals(3, solution.countBinarySubstrings("00011111"));
    }
}
