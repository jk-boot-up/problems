package com.jk.explore.problems.leetcode.p0792.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MatchingSubsequencesTest {

    private final MatchingSubsequences solution = new MatchingSubsequences();

    @Test
    void examples() {
        assertEquals(3, solution.numMatchingSubseq("abcde", new String[]{"a","bb","acd","ace"}));
        assertEquals(2, solution.numMatchingSubseq("dsahjpjauf", new String[]{"ahjpjau","ja","ahbwzgqnuk","tnmlanowax"}));
        assertEquals(1, solution.numMatchingSubseq("aab", new String[]{"aa","aaa"}));
    }
}
