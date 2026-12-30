package com.jk.explore.problems.leetcode.p0071.v1;

import java.util.LinkedList;

public class SimplifyPath {

    public String simplifyPath(String path) {
        String[] parts = path.split("/");
        LinkedList<String> names = new LinkedList<>();
        int skip = 0;
        for (int i = parts.length - 1; i >= 0; i--) {
            if (parts[i].isEmpty() || parts[i].equals(".")) continue;
            if (parts[i].equals("..")) skip++;
            else if (skip > 0) skip--;
            else names.addFirst(parts[i]);
        }
        return "/" + String.join("/", names);
    }
}
