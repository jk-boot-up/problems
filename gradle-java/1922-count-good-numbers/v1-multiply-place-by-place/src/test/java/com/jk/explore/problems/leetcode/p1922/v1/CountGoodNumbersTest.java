package com.jk.explore.problems.leetcode.p1922.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountGoodNumbersTest {

    private final CountGoodNumbers solution = new CountGoodNumbers();

    @Test
    void examples() {
        assertEquals(5, solution.countGoodNumbers(1));
        assertEquals(400, solution.countGoodNumbers(4));
        assertEquals(564908303, solution.countGoodNumbers(50));
        assertEquals(2000, solution.countGoodNumbers(5));
    }
}
