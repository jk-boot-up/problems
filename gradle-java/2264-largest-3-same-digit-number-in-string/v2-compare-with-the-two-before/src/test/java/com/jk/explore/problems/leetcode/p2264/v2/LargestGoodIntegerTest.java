package com.jk.explore.problems.leetcode.p2264.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LargestGoodIntegerTest {

    private final LargestGoodInteger solution = new LargestGoodInteger();

    @Test
    void examples() {
        assertEquals("777", solution.largestGoodInteger("6777133339"));
        assertEquals("000", solution.largestGoodInteger("2300019"));
        assertEquals("", solution.largestGoodInteger("42352338"));
    }
}
