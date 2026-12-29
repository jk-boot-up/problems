package com.jk.explore.problems.leetcode.p0233.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class NumberOfDigitOneTest {

    private final NumberOfDigitOne solution = new NumberOfDigitOne();

    @Test
    void examples() {
        assertEquals(6, solution.countDigitOne(13));
        assertEquals(0, solution.countDigitOne(0));
        assertEquals(1, solution.countDigitOne(1));
        assertEquals(301, solution.countDigitOne(1000));
        assertEquals(600001, solution.countDigitOne(1000000));
    }
}
