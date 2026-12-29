package com.jk.explore.problems.leetcode.p1312.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PalindromeInsertionsTest {

    private final PalindromeInsertions solution = new PalindromeInsertions();

    @Test
    void examples() {
        assertEquals(0, solution.minInsertions("zzazz"));
        assertEquals(2, solution.minInsertions("mbadm"));
        assertEquals(5, solution.minInsertions("leetcode"));
        assertEquals(0, solution.minInsertions("a"));
    }
}
