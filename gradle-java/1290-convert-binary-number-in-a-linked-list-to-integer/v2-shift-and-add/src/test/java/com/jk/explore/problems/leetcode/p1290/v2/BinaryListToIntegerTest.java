package com.jk.explore.problems.leetcode.p1290.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BinaryListToIntegerTest {

    private final BinaryListToInteger solution = new BinaryListToInteger();

    @Test
    void examples() {
        assertEquals(5, solution.getDecimalValue(ListNode.of(1, 0, 1)));
        assertEquals(0, solution.getDecimalValue(ListNode.of(0)));
        assertEquals(18880, solution.getDecimalValue(ListNode.of(1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0)));
    }
}
