package com.jk.explore.problems.leetcode.p3399.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class ShortestIdenticalRunTest {

    private final ShortestIdenticalRun solution = new ShortestIdenticalRun();

    @Test
    void examples() {
        assertEquals(2, solution.minLength("000001", 1));
        assertEquals(1, solution.minLength("0000", 2));
        assertEquals(1, solution.minLength("0101", 0));
        assertEquals(2, solution.minLength("0011", 1));
        assertEquals(3, solution.minLength("0000000111", 1));
        assertEquals(7, solution.minLength("0000000", 0));
    }
}
