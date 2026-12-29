package com.jk.explore.problems.leetcode.p0664.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class StrangePrinterTest {

    private final StrangePrinter solution = new StrangePrinter();

    @Test
    void examples() {
        assertEquals(2, solution.strangePrinter("aaabbb"));
        assertEquals(2, solution.strangePrinter("aba"));
        assertEquals(3, solution.strangePrinter("abcba"));
        assertEquals(1, solution.strangePrinter("zzzz"));
        assertEquals(5, solution.strangePrinter("abcabc"));
    }
}
