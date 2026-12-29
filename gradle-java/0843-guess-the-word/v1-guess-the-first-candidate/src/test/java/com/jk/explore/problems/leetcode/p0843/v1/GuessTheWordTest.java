package com.jk.explore.problems.leetcode.p0843.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GuessTheWordTest {

    private final GuessTheWord solution = new GuessTheWord();

    private void check(String secret, String... words) {
        boolean[] found = {false};
        int[] calls = {0};
        solution.findSecretWord(words, w -> {
            calls[0]++;
            int m = 0;
            for (int i = 0; i < 6; i++) if (w.charAt(i) == secret.charAt(i)) m++;
            if (m == 6) found[0] = true;
            return m;
        });
        assertTrue(found[0]);
        assertTrue(calls[0] <= 10);
    }

    @Test
    void examples() {
        check("acckzz", "acckzz", "ccbazz", "eiowzz", "abcczz");
        check("hamada", "hamada", "khaled");
        check("eiowzz", "acckzz", "ccbazz", "eiowzz", "abcczz");
        check("zzzzzz", "zzzzzz");
    }
}
