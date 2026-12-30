package com.jk.explore.problems.leetcode.p0784.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class LetterCasePermutationTest {

    private final LetterCasePermutation solution = new LetterCasePermutation();

    private void check(String s, String... expected) {
        List<String> out = new ArrayList<>(solution.letterCasePermutation(s));
        Collections.sort(out);
        Arrays.sort(expected);
        assertEquals(List.of(expected), out);
    }

    @Test
    void examples() {
        check("a1b2", "a1b2", "a1B2", "A1b2", "A1B2");
        check("3z4", "3z4", "3Z4");
        check("12", "12");
        check("C", "c", "C");
    }
}
