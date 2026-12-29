package com.jk.explore.problems.leetcode.p1903.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestOddNumberTest {

    private final LargestOddNumber solution = new LargestOddNumber();

    @Test
    void examples() {
        assertEquals("5", solution.largestOddNumber("52"));
        assertEquals("", solution.largestOddNumber("4206"));
        assertEquals("35427", solution.largestOddNumber("35427"));
    }
}
