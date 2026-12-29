package com.jk.explore.problems.leetcode.p0940.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class DistinctSubsequencesTest {

    private final DistinctSubsequences solution = new DistinctSubsequences();

    @Test
    void examples() {
        assertEquals(7, solution.distinctSubseqII("abc"));
        assertEquals(6, solution.distinctSubseqII("aba"));
        assertEquals(3, solution.distinctSubseqII("aaa"));
    }
}
