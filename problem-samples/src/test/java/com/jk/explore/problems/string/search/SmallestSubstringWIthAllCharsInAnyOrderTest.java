package com.jk.explore.problems.string.search;

import org.junit.jupiter.api.Assertions;
import org.junit.jupiter.api.Test;

public class SmallestSubstringWIthAllCharsInAnyOrderTest {

    @Test
    public void searchPattern() {
        SmallestSubstringWIthAllCharsInAnyOrder cut = new SmallestSubstringWIthAllCharsInAnyOrder();
        String smallest = cut.shortestSubstringWindow("abcdaacxayz", "aacd");
        Assertions.assertEquals( "cdaa", smallest);
    }

    @Test
    public void moreThan127OfTheSameCharacter() {
        String pattern = String.join("", java.util.Collections.nCopies(200, "a"));
        Assertions.assertEquals(pattern, new SmallestSubstringWIthAllCharsInAnyOrder().shortestSubstringWindow("b" + pattern + "b", pattern));
    }
}
