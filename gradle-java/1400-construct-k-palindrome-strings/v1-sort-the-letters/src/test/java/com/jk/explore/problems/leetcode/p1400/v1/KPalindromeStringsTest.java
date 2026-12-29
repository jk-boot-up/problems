package com.jk.explore.problems.leetcode.p1400.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class KPalindromeStringsTest {

    private final KPalindromeStrings solution = new KPalindromeStrings();

    @Test
    void examples() {
        assertTrue(solution.canConstruct("annabelle", 2));
        assertFalse(solution.canConstruct("leetcode", 3));
        assertTrue(solution.canConstruct("true", 4));
        assertFalse(solution.canConstruct("aa", 3));
    }
}
