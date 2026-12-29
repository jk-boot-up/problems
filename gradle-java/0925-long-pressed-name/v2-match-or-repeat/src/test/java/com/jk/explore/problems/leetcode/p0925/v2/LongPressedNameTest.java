package com.jk.explore.problems.leetcode.p0925.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LongPressedNameTest {

    private final LongPressedName solution = new LongPressedName();

    @Test
    void examples() {
        assertTrue(solution.isLongPressedName("alex", "aaleex"));
        assertFalse(solution.isLongPressedName("saeed", "ssaaedd"));
        assertTrue(solution.isLongPressedName("aab", "aaabb"));
        assertFalse(solution.isLongPressedName("alex", "aaleexa"));
        assertFalse(solution.isLongPressedName("alexd", "ale"));
    }
}
