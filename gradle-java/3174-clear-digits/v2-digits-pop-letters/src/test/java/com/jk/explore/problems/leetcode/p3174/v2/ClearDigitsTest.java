package com.jk.explore.problems.leetcode.p3174.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ClearDigitsTest {

    private final ClearDigits solution = new ClearDigits();

    @Test
    void examples() {
        assertEquals("abc", solution.clearDigits("abc"));
        assertEquals("", solution.clearDigits("cb34"));
        assertEquals("ae", solution.clearDigits("ab1cd23e"));
    }
}
