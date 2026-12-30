package com.jk.explore.problems.leetcode.p1002.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class CommonCharactersTest {

    private final CommonCharacters solution = new CommonCharacters();

    private void check(String[] words, String... expected) {
        List<String> out = new ArrayList<>(solution.commonChars(words));
        Collections.sort(out);
        assertEquals(List.of(expected), out);
    }

    @Test
    void examples() {
        check(new String[]{"bella","label","roller"}, "e", "l", "l");
        check(new String[]{"cool","lock","cook"}, "c", "o");
        check(new String[]{"a","b"});
        check(new String[]{"aab"}, "a", "a", "b");
    }
}
