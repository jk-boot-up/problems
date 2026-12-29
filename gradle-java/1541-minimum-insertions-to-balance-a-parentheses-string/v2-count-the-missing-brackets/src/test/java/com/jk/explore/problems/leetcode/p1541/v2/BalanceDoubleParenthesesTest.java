package com.jk.explore.problems.leetcode.p1541.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class BalanceDoubleParenthesesTest {

    private final BalanceDoubleParentheses solution = new BalanceDoubleParentheses();

    @Test
    void examples() {
        assertEquals(1, solution.minInsertions("(()))"));
        assertEquals(0, solution.minInsertions("())"));
        assertEquals(3, solution.minInsertions("))())("));
        assertEquals(5, solution.minInsertions(")))))))"));
    }
}
