# Devirtualized pseudocode — chain driver_1403d6d49

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d6d49` |
| seed | `0xbc8111bde9fec987` |
| insns_emulated | `1186` |
| expected_insns | `974` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1079 |
| raw mem_writes | 1281 |
| stmts after lifting | 2360 |
| constant-only writes before fold | 1469 |
| constant-only writes after fold  | 1469 |
| byte-stores coalesced | 133 |
| stmts killed by DCE | 856 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feeb0
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2824 + v2818)
    t2 = (v2949 - v2939)
    t3 = (v2961 + v2953)
    t4 = (v2980 + v2939)
    t5 = (v3137 - v3135)
    t6 = (v3128 + v3139)
    t7 = (v3195 + v3147)
    t8 = (v2818 - v3561)
    t9 = (v3563 + v3554)
   t10 = (v3579 + v3267)
   t11 = (v3614 + v3606)
   t12 = (v3640 + v3139)
   t13 = (v3666 + v3658)
   t14 = (v3682 - v3676)
   t15 = (v3676 + v4020)
   t16 = (v4729 ^ v4725)
   t17 = (v4731 * v4725)
   t18 = (v4742 >> 0x3c)
   t19 = (v4751 >> 0x20)
   t20 = (v4753 >> (zext<64>(extract<7:0>(v4744)) & 0x3f))
   t21 = (v4769 ^ v4767)
   t22 = (v4771 * v4767)
   t23 = (v4782 >> 0x3c)
   t24 = (v4791 >> 0x20)
   t25 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t26 = (v4760 ^ v4738)
   t27 = (v4807 * v4725)
   t28 = (v4800 ^ v4778)
   t29 = (v4818 * v4767)
   t30 = (v4814 ^ v4825)
   t31 = (v4836 + v4829)
   t32 = (v4848 ^ v4846)
   t33 = (v4850 * v4846)
   t34 = (v4861 >> 0x3c)
   t35 = (v4870 >> 0x20)
   t36 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
   t37 = (v4879 ^ v4857)
   t38 = (v4886 * v4846)
   t39 = (v4893 ^ v4825)
   t40 = (v4904 ^ v4897)
   t41 = (v4915 ^ v4913)
   t42 = (v4917 * v4913)
   t43 = (v4928 >> 0x3c)
   t44 = (v4937 >> 0x20)
   t45 = (v4939 >> (zext<64>(extract<7:0>(v4930)) & 0x3f))
   t46 = (v4946 ^ v4924)
   t47 = (v4953 * v4913)
   t48 = (v4960 ^ v4825)
   t49 = (v4971 ^ v4964)
   t50 = (v4973 | v4906)
   t51 = concat(0x0, ((v4992 == 1) ? 0x1 : 0x0))
   t52 = (v4998 ^ v4996)
   t53 = (v5000 * v4996)
   t54 = (v5011 >> 0x3c)
   t55 = (v5020 >> 0x20)
   t56 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t57 = (v5029 ^ v5007)
   t58 = (v5036 * v4996)
   t59 = (v5043 ^ v4825)
   t60 = concat(0x0, ((v5062 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v5068)
   t62 = (v4838 * v5076)
   t63 = (v5306 - v5280)
   t64 = (v5509 - v5501)
   t65 = (v5519 + v5511)
   t66 = (v5598 - v5609)
   t67 = (v5625 + v5617)
   t68 = (v5723 - v5721)
   t69 = (v5750 - v5609)
   t70 = (v5776 + v5768)
   t71 = (v5790 ^ v5786)
   t72 = (v5792 * v5786)
   t73 = (v5803 >> 0x3c)
   t74 = (v5812 >> 0x20)
   t75 = (v5814 >> (zext<64>(extract<7:0>(v5805)) & 0x3f))
   t76 = (v5830 ^ v5828)
   t77 = (v5832 * v5828)
   t78 = (v5843 >> 0x3c)
   t79 = (v5852 >> 0x20)
   t80 = (v5854 >> (zext<64>(extract<7:0>(v5845)) & 0x3f))
   t81 = (v5821 ^ v5799)
   t82 = (v5868 * v5786)
   t83 = (v5861 ^ v5839)
   t84 = (v5879 * v5828)
   t85 = (v5886 ^ v5875)
   t86 = (v5897 ^ v5890)
   t87 = (v5908 ^ v5906)
   t88 = (v5910 * v5906)
   t89 = (v5921 >> 0x3c)
   t90 = (v5930 >> 0x20)
   t91 = (v5932 >> (zext<64>(extract<7:0>(v5923)) & 0x3f))
   t92 = (v5939 ^ v5917)
   t93 = (v5946 * v5906)
   t94 = (v5953 ^ v5875)
   t95 = (v5964 ^ v5957)
   t96 = (v5975 ^ v5973)
   t97 = (v5977 * v5973)
   t98 = (v5988 >> 0x3c)
   t99 = (v5997 >> 0x20)
  t100 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
  t101 = (v5966 | v5899)
  t102 = (v6006 ^ v5984)
  t103 = (v6020 * v5973)
  t104 = (v6027 ^ v5875)
  t105 = (v6038 ^ v6031)
  t106 = (v6040 | v6013)
  t107 = concat(0x0, ((v6078 == 1) ? 0x1 : 0x0))
  t108 = (v6095 ^ v6093)
  t109 = (v6097 * v6093)
  t110 = (v6108 >> 0x3c)
  t111 = (v6117 >> 0x20)
  t112 = (v6119 >> (zext<64>(extract<7:0>(v6110)) & 0x3f))
  t113 = (v6126 ^ v6104)
  t114 = (v6133 * v6093)
  t115 = (v6140 ^ v5875)
  t116 = (v6151 - v5609)
  t117 = (v6185 + v6177)
  t118 = (v5721 + v2792)
  t119 = (v6219 + v6211)
  t120 = (v6276 - v6269)
  t121 = (v6278 + v6306)
  t122 = (v6344 + v6278)
  t123 = (v6505 - v6512)
  t124 = (v6522 + v6514)
  t125 = (v6538 - v6512)
  t126 = (v6563 + v6555)
  t127 = (v6631 * v6633)
  t128 = -(v6745)
  t129 = (v6792 & v6790)
  t130 = (v6776 & v6790)
  t131 = (v6765 >> 0x26)
  t132 = zext<?>(v6824)
  t133 = zext<?>(v6840)
  t134 = zext<?>(v6864)
  t135 = (v6865 << 0x26)
  t136 = (v6880 + v6873)
  t137 = (v7190 - v7040)
  t138 = (v7202 * v7204)
  t139 = (v7210 + v7206)
  t140 = (v7240 + v7232)
  t141 = -(v7200)
  t142 = (v7394 + v7386)
  t143 = (v7500 * v7204)
  t144 = (v7514 + v7506)
  t145 = (v7536 + v7528)
  t146 = (v7558 + v7550)
  t147 = (v7502 + v3044)
  t148 = (v7612 + v6246)
  t149 = (v7628 + v7620)
  t150 = concat(extract<63:8>(v7714), 0x0)
  t151 = extract<63:56>(v2048)
  t152 = extract<55:48>(v2048)
  t153 = extract<47:40>(v2048)
  t154 = extract<39:32>(v2048)
  t155 = extract<31:24>(v2048)
  t156 = extract<23:16>(v2048)
  t157 = extract<15:8>(v2048)
  t158 = extract<63:56>(v2050)
  t159 = extract<55:48>(v2050)
  t160 = extract<47:40>(v2050)
  t161 = extract<39:32>(v2050)
  t162 = extract<31:24>(v2050)
  t163 = extract<23:16>(v2050)
  t164 = extract<15:8>(v2050)
  t165 = extract<63:56>(v2054)
  t166 = extract<55:48>(v2054)
  t167 = extract<47:40>(v2054)
  t168 = extract<39:32>(v2054)
  t169 = extract<31:24>(v2054)
  t170 = extract<23:16>(v2054)
  t171 = extract<15:8>(v2054)
  t172 = extract<63:56>(v2058)
  t173 = extract<55:48>(v2058)
  t174 = extract<47:40>(v2058)
  t175 = extract<39:32>(v2058)
  t176 = extract<31:24>(v2058)
  t177 = extract<23:16>(v2058)
  t178 = extract<15:8>(v2058)
  t179 = extract<63:56>(v2056)
  t180 = extract<55:48>(v2056)
  t181 = extract<47:40>(v2056)
  t182 = extract<39:32>(v2056)
  t183 = extract<31:24>(v2056)
  t184 = extract<23:16>(v2056)
  t185 = extract<15:8>(v2056)
  t186 = extract<63:56>(v2051)
  t187 = extract<55:48>(v2051)
  t188 = extract<47:40>(v2051)
  t189 = extract<39:32>(v2051)
  t190 = extract<31:24>(v2051)
  t191 = extract<23:16>(v2051)
  t192 = extract<15:8>(v2051)
  t193 = extract<63:56>(v2053)
  t194 = extract<55:48>(v2053)
  t195 = extract<47:40>(v2053)
  t196 = extract<39:32>(v2053)
  t197 = extract<31:24>(v2053)
  t198 = extract<23:16>(v2053)
  t199 = extract<15:8>(v2053)
  t200 = extract<63:56>(v2055)
  t201 = extract<55:48>(v2055)
  t202 = extract<47:40>(v2055)
  t203 = extract<39:32>(v2055)
  t204 = extract<31:24>(v2055)
  t205 = extract<23:16>(v2055)
  t206 = extract<15:8>(v2055)
  t207 = extract<63:56>(v2057)
  t208 = extract<55:48>(v2057)
  t209 = extract<47:40>(v2057)
  t210 = extract<39:32>(v2057)
  t211 = extract<31:24>(v2057)
  t212 = extract<23:16>(v2057)
  t213 = extract<15:8>(v2057)
  t214 = extract<63:56>(v2403)
  t215 = extract<55:48>(v2403)
  t216 = extract<47:40>(v2403)
  t217 = extract<39:32>(v2403)
  t218 = extract<31:24>(v2403)
  t219 = extract<23:16>(v2403)
  t220 = extract<15:8>(v2403)
  t221 = extract<63:56>(v2059)
  t222 = extract<55:48>(v2059)
  t223 = extract<47:40>(v2059)
  t224 = extract<39:32>(v2059)
  t225 = extract<31:24>(v2059)
  t226 = extract<23:16>(v2059)
  t227 = extract<15:8>(v2059)
  t228 = extract<63:56>(v2049)
  t229 = extract<55:48>(v2049)
  t230 = extract<47:40>(v2049)
  t231 = extract<39:32>(v2049)
  t232 = extract<31:24>(v2049)
  t233 = extract<23:16>(v2049)
  t234 = extract<15:8>(v2049)
  t235 = extract<63:56>(v2805)
  t236 = extract<55:48>(v2805)
  t237 = extract<47:40>(v2805)
  t238 = extract<39:32>(v2805)
  t239 = extract<31:24>(v2805)
  t240 = extract<23:16>(v2805)
  t241 = extract<15:8>(v2805)
  t242 = extract<63:56>(v2992)
  t243 = extract<55:48>(v2992)
  t244 = extract<47:40>(v2992)
  t245 = extract<39:32>(v2992)
  t246 = extract<31:24>(v2992)
  t247 = extract<23:16>(v2992)
  t248 = extract<15:8>(v2992)
  t249 = extract<63:56>(v3005)
  t250 = extract<55:48>(v3005)
  t251 = extract<47:40>(v3005)
  t252 = extract<39:32>(v3005)
  t253 = extract<31:24>(v3005)
  t254 = extract<23:16>(v3005)
  t255 = extract<15:8>(v3005)
  t256 = extract<63:56>(v3018)
  t257 = extract<55:48>(v3018)
  t258 = extract<47:40>(v3018)
  t259 = extract<39:32>(v3018)
  t260 = extract<31:24>(v3018)
  t261 = extract<23:16>(v3018)
  t262 = extract<15:8>(v3018)
  t263 = extract<63:56>(v3057)
  t264 = extract<55:48>(v3057)
  t265 = extract<47:40>(v3057)
  t266 = extract<39:32>(v3057)
  t267 = extract<31:24>(v3057)
  t268 = extract<23:16>(v3057)
  t269 = extract<15:8>(v3057)
  t270 = extract<63:56>(v3083)
  t271 = extract<55:48>(v3083)
  t272 = extract<47:40>(v3083)
  t273 = extract<39:32>(v3083)
  t274 = extract<31:24>(v3083)
  t275 = extract<23:16>(v3083)
  t276 = extract<15:8>(v3083)
  t277 = extract<63:56>(v3096)
  t278 = extract<55:48>(v3096)
  t279 = extract<47:40>(v3096)
  t280 = extract<39:32>(v3096)
  t281 = extract<31:24>(v3096)
  t282 = extract<23:16>(v3096)
  t283 = extract<15:8>(v3096)
  t284 = extract<63:56>(v3109)
  t285 = extract<55:48>(v3109)
  t286 = extract<47:40>(v3109)
  t287 = extract<39:32>(v3109)
  t288 = extract<31:24>(v3109)
  t289 = extract<23:16>(v3109)
  t290 = extract<15:8>(v3109)
  t291 = (v5047 - v5054)
  t292 = (extract<31:0>(v5066) & extract<31:0>(v4994))
  t293 = extract<63:56>(v5069)
  t294 = extract<55:48>(v5069)
  t295 = extract<47:40>(v5069)
  t296 = extract<39:32>(v5069)
  t297 = extract<31:24>(v5068)
  t298 = extract<23:16>(v5068)
  t299 = extract<15:8>(v5068)
  t300 = extract<63:56>(v6246)
  t301 = extract<55:48>(v6246)
  t302 = extract<47:40>(v6246)
  t303 = extract<39:32>(v6246)
  t304 = extract<31:24>(v6246)
  t305 = extract<23:16>(v6246)
  t306 = extract<15:8>(v6246)
  t307 = extract<31:0>(v6815)
  t308 = (v6801 - v6794)
  t309 = (extract<31:0>(v6815) + zext<?>(v6834))
  t310 = (v6840 - (v6824 + zext<?>(v6858)))
  t311 = extract<63:56>(v7072)
  t312 = extract<55:48>(v7072)
  t313 = extract<47:40>(v7072)
  t314 = extract<39:32>(v7072)
  t315 = extract<31:24>(v7072)
  t316 = extract<23:16>(v7072)
  t317 = extract<15:8>(v7072)
  t318 = extract<63:56>(v6616)
  t319 = extract<55:48>(v6616)
  t320 = extract<47:40>(v6616)
  t321 = extract<39:32>(v6616)
  t322 = extract<31:24>(v6616)
  t323 = extract<23:16>(v6616)
  t324 = extract<15:8>(v6616)
  t325 = extract<63:56>(v6643)
  t326 = extract<55:48>(v6643)
  t327 = extract<47:40>(v6643)
  t328 = extract<39:32>(v6643)
  t329 = extract<31:24>(v6643)
  t330 = extract<23:16>(v6643)
  t331 = extract<15:8>(v6643)
  t332 = extract<63:56>(v6936)
  t333 = extract<55:48>(v6936)
  t334 = extract<47:40>(v6936)
  t335 = extract<39:32>(v6936)
  t336 = extract<31:24>(v6936)
  t337 = extract<23:16>(v6936)
  t338 = extract<15:8>(v6936)
  t339 = extract<63:56>(v7171)
  t340 = extract<55:48>(v7171)
  t341 = extract<47:40>(v7171)
  t342 = extract<39:32>(v7171)
  t343 = extract<31:24>(v7171)
  t344 = extract<23:16>(v7171)
  t345 = extract<15:8>(v7171)
  t346 = extract<63:56>(v7319)
  t347 = extract<55:48>(v7319)
  t348 = extract<47:40>(v7319)
  t349 = extract<39:32>(v7319)
  t350 = extract<31:24>(v7319)
  t351 = extract<23:16>(v7319)
  t352 = extract<15:8>(v7319)
  t353 = extract<63:56>(v7684)
  t354 = extract<55:48>(v7684)
  t355 = extract<47:40>(v7684)
  t356 = extract<39:32>(v7684)
  t357 = extract<31:24>(v7684)
  t358 = extract<23:16>(v7684)
  t359 = extract<15:8>(v7684)
  t360 = extract<63:56>(v7714)
  t361 = extract<55:48>(v7714)
  t362 = extract<47:40>(v7714)
  t363 = extract<39:32>(v7714)
  t364 = extract<31:24>(v7714)
  t365 = extract<23:16>(v7714)
  t366 = extract<15:8>(v7714)
  t367 = extract<63:56>(v7700)
  t368 = extract<55:48>(v7700)
  t369 = extract<47:40>(v7700)
  t370 = extract<39:32>(v7700)
  t371 = extract<31:24>(v7700)
  t372 = extract<23:16>(v7700)
  t373 = extract<15:8>(v7700)
  t374 = extract<63:56>(v7676)
  t375 = extract<55:48>(v7676)
  t376 = extract<47:40>(v7676)
  t377 = extract<39:32>(v7676)
  t378 = extract<31:24>(v7676)
  t379 = extract<23:16>(v7676)
  t380 = extract<15:8>(v7676)
  t381 = extract<63:56>(v7698)
  t382 = extract<55:48>(v7698)
  t383 = extract<47:40>(v7698)
  t384 = extract<39:32>(v7698)
  t385 = extract<31:24>(v7698)
  t386 = extract<23:16>(v7698)
  t387 = extract<15:8>(v7698)
  t388 = extract<63:56>(v7716)
  t389 = extract<55:48>(v7716)
  t390 = extract<47:40>(v7716)
  t391 = extract<39:32>(v7716)
  t392 = extract<31:24>(v7716)
  t393 = extract<23:16>(v7716)
  t394 = extract<15:8>(v7716)
  t395 = extract<63:56>(v7706)
  t396 = extract<55:48>(v7706)
  t397 = extract<47:40>(v7706)
  t398 = extract<39:32>(v7706)
  t399 = extract<31:24>(v7706)
  t400 = extract<23:16>(v7706)
  t401 = extract<15:8>(v7706)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401938b4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a30aa7: mov rbp, rsp
    rbp = v2770;

    // 0x141a30ab1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141a30abc: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141a30ac5: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141a30acd: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141a30b06: mov r9, rdi
    r9 = v2862;

    // 0x141a30b37: mov rsi, rdi
    rsi = v2924;

    // 0x141a30b41: add rax, rdx
    rax = t1;

    // 0x141a30b4b: mov rcx, rdi
    rcx = v2947;

    // 0x141a30b4e: mov r13, rdi
    r13 = v2947;

    // 0x141a30b51: sub rcx, rax
    rcx = t2;

    // 0x141a30b5e: add r8, rcx
    r8 = t3;

    // 0x141a30b61: mov rdi, rsi
    rdi = v2926;

    // 0x141a30b64: or rdi, r9
    rdi = v2971;

    // 0x141a30b67: imul r8, rdi
    r8 = v2963;

    // 0x141a30b6b: add r8, rax
    r8 = t4;

    // 0x141a30b6e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141a30b7a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141a30b83: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141a30b92: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141a30b9e: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141a30baa: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141a30bb9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141a30bc8: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141a30bd7: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141a30be6: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141a30c14: mov r9, rdx
    r9 = v2818;

    // 0x141a30c17: sub r9, rsi
    r9 = t5;

    // 0x141a30c1a: add r10, r9
    r10 = t6;

    // 0x141a30c27: mov r14, r15
    r14 = v3124;

    // 0x141a30c2a: xor r14, r11
    r14 = v3155;

    // 0x141a30c31: mov rcx, r14
    rcx = v3166;

    // 0x141a30c38: mov r8, r14
    r8 = v3166;

    // 0x141a30c4c: add rax, r10
    rax = t7;

    // 0x141a30c60: mov r11, r15
    r11 = v3124;

    // 0x141a30c63: xor r11, r10
    r11 = v3216;

    // 0x141a30c6a: mov rcx, r11
    rcx = v3227;

    // 0x141a30c71: mov r14, r11
    r14 = v3227;

    // 0x141a30c8c: mov r13, r14
    r13 = v3263;

    // 0x141a30cb2: mov r11, r15
    r11 = v3124;

    // 0x141a30cb9: mov r14, r15
    r14 = v3124;

    // 0x141a30cbc: xor r14, r8
    r14 = v3324;

    // 0x141a30cc3: mov rcx, r14
    rcx = v3348;

    // 0x141a30cca: mov r15, r14
    r15 = v3348;

    // 0x141a30d00: or rcx, r10
    rcx = v3304;

    // 0x141a30d11: mov r14, r11
    r14 = v3326;

    // 0x141a30d14: xor r14, r10
    r14 = v3451;

    // 0x141a30d1b: mov rcx, r14
    rcx = v3462;

    // 0x141a30d22: mov r15, r14
    r15 = v3462;

    // 0x141a30d5c: mov r8, rcx
    r8 = v3543;

    // 0x141a30d73: sub rdx, r13
    rdx = t8;

    // 0x141a30d76: add rdx, rcx
    rdx = t9;

    // 0x141a30d79: imul rax, r8
    rax = v3197;

    // 0x141a30d81: add rax, rsi
    rax = t10;

    // 0x141a30d89: sub rdx, rax
    rdx = v3571;

    // 0x141a30d96: add rcx, rdx
    rcx = t11;

    // 0x141a30d99: add rax, r13
    rax = v3561;

    // 0x141a30db6: add rax, r9
    rax = t12;

    // 0x141a30dc3: add r10, rax
    r10 = t13;

    // 0x141a30dc6: imul r10, r8
    r10 = v3668;

    // 0x141a30dd1: sub r13, r10
    r13 = t14;

    // 0x141a30dd4: imul r13, rdi
    r13 = v3690;

    // 0x141a30ddf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3044;

    // 0x141a30de3: mov rdi, rcx
    rdi = v3713;

    // 0x141a30e1a: mov rcx, r15
    rcx = v3772;

    // 0x141a30e37: mov r12, rdx
    r12 = v3636;

    // 0x141a30e3a: mov r14, rdx
    r14 = v3636;

    // 0x141a30e3d: xor r14, r11
    r14 = v3800;

    // 0x141a30e44: mov rcx, r14
    rcx = v3813;

    // 0x141a30e4b: mov rsi, r14
    rsi = v3813;

    // 0x141a30e5f: xor rdx, r8
    rdx = v3842;

    // 0x141a30e66: mov rcx, rdx
    rcx = v3851;

    // 0x141a30e6d: mov rax, rdx
    rax = v3851;

    // 0x141a30e95: mov r11, rcx
    r11 = v3911;

    // 0x141a30ea9: mov rdx, r12
    rdx = v3802;

    // 0x141a30eac: xor rdx, rax
    rdx = v3931;

    // 0x141a30eb3: mov rcx, rdx
    rcx = v3942;

    // 0x141a30eba: mov r8, rdx
    r8 = v3942;

    // 0x141a30eed: add r10, rcx
    r10 = t15;

    // 0x141a30ef0: imul r9, qword ptr [rbp - 0x20]
    r9 = v3755;

    // 0x141a30ef5: mov r14, qword ptr [rbp - 0x50]
    r14 = v3267;

    // 0x141a30f04: or rax, r11
    rax = v3918;

    // 0x141a30f19: mov rdx, r12
    rdx = v3802;

    // 0x141a30f1c: xor rdx, rax
    rdx = v4064;

    // 0x141a30f23: mov rcx, rdx
    rcx = v4086;

    // 0x141a30f2a: mov r11, rdx
    r11 = v4086;

    // 0x141a30f62: imul rbx, rax
    rbx = v3792;

    // 0x141a30f66: mov r10, rax
    r10 = v4168;

    // 0x141a30f69: mov r8, qword ptr [rbp - 0x68]
    r8 = v3044;

    // 0x141a30f6d: mov rcx, r8
    rcx = v4181;

    // 0x141a30f80: sub rdi, r9
    rdi = v4203;

    // 0x141a30f90: lea rdx, [r9 + r13]
    rdx = v4185;

    // 0x141a30f94: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2862;

    // 0x141a30f9c: mov rax, qword ptr [rax + rdx]
    rax = v3802;

    // 0x141a30fb1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2820;

    // 0x141a30fc9: mov r9, qword ptr [rbp - 0x20]
    r9 = v3550;

    // 0x141a30fcd: imul rax, r9
    rax = v4271;

    // 0x141a30ff8: imul rsi, r10
    rsi = v4312;

    // 0x141a30fff: mov r11, qword ptr [rbp - 0x10]
    r11 = v2894;

    // 0x141a31007: add r13, rax
    r13 = v4185;

    // 0x141a3100a: sub rdx, rax
    rdx = v4343;

    // 0x141a3101e: mov rax, qword ptr [rax + r13]
    rax = v3802;

    // 0x141a31033: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3031;

    // 0x141a31037: mov rcx, rsi
    rcx = v4409;

    // 0x141a3105e: mov rcx, r14
    rcx = v4413;

    // 0x141a31064: mov r15, rsi
    r15 = v4409;

    // 0x141a31067: mov rsi, rcx
    rsi = v4452;

    // 0x141a3106a: mov r12, rcx
    r12 = v4452;

    // 0x141a3107d: imul rdx, r9
    rdx = v4433;

    // 0x141a31081: mov r14, r9
    r14 = v4279;

    // 0x141a310a4: imul rsi, r10
    rsi = v4517;

    // 0x141a310b2: sub rdx, rcx
    rdx = v4537;

    // 0x141a310c5: add rax, rcx
    rax = v4567;

    // 0x141a310c8: mov r9, rdi
    r9 = v4231;

    // 0x141a310cf: add rax, rsi
    rax = v4575;

    // 0x141a3110d: mov r12, rbx
    r12 = v4252;

    // 0x141a31113: sub rdx, rsi
    rdx = v4648;

    // 0x141a31126: add rcx, rsi
    rcx = v4674;

    // 0x141a3113a: add rdx, rdi
    rdx = v4692;

    // 0x141a31155: mov r10, qword ptr [rbp - 0x80]
    r10 = v3005;

    // 0x141a31159: mov rdi, r10
    rdi = v4727;

    // 0x141a3115c: xor rdi, rsi
    rdi = t16;

    // 0x141a3115f: imul rdi, rsi
    rdi = t17;

    // 0x141a31163: mov rcx, rdi
    rcx = v4738;

    // 0x141a31166: shr rcx, 0x3c
    rcx = t18;

    // 0x141a3116a: mov rdx, rdi
    rdx = v4738;

    // 0x141a3116d: shr rdx, 0x20
    rdx = t19;

    // 0x141a31171: shr rdx, cl
    rdx = t20;

    // 0x141a3117e: mov r9, r10
    r9 = v4727;

    // 0x141a31181: xor r9, r8
    r9 = t21;

    // 0x141a31184: imul r9, r8
    r9 = t22;

    // 0x141a31188: mov rcx, r9
    rcx = v4778;

    // 0x141a3118b: shr rcx, 0x3c
    rcx = t23;

    // 0x141a3118f: mov rax, r9
    rax = v4778;

    // 0x141a31192: shr rax, 0x20
    rax = t24;

    // 0x141a31196: shr rax, cl
    rax = t25;

    // 0x141a31199: xor rdx, rdi
    rdx = t26;

    // 0x141a3119c: imul rdx, rsi
    rdx = t27;

    // 0x141a311a0: xor rax, r9
    rax = t28;

    // 0x141a311a3: imul rax, r8
    rax = t29;

    // 0x141a311a7: xor rdx, rax
    rdx = t30;

    // 0x141a311b4: add r13, rdx
    r13 = t31;

    // 0x141a311c1: mov rsi, r10
    rsi = v4727;

    // 0x141a311c4: xor rsi, rdx
    rsi = t32;

    // 0x141a311c7: imul rsi, rdx
    rsi = t33;

    // 0x141a311cb: mov rcx, rsi
    rcx = v4857;

    // 0x141a311ce: shr rcx, 0x3c
    rcx = t34;

    // 0x141a311d2: mov rdi, rsi
    rdi = v4857;

    // 0x141a311d5: shr rdi, 0x20
    rdi = t35;

    // 0x141a311d9: shr rdi, cl
    rdi = t36;

    // 0x141a311dc: xor rdi, rsi
    rdi = t37;

    // 0x141a311df: imul rdi, rdx
    rdi = t38;

    // 0x141a311e3: xor rdi, rax
    rdi = t39;

    // 0x141a311f0: xor rsi, rdi
    rsi = t40;

    // 0x141a311fd: mov rdi, r10
    rdi = v4727;

    // 0x141a31200: xor rdi, rdx
    rdi = t41;

    // 0x141a31203: imul rdi, rdx
    rdi = t42;

    // 0x141a31207: mov rcx, rdi
    rcx = v4924;

    // 0x141a3120a: shr rcx, 0x3c
    rcx = t43;

    // 0x141a3120e: mov r8, rdi
    r8 = v4924;

    // 0x141a31211: shr r8, 0x20
    r8 = t44;

    // 0x141a31215: shr r8, cl
    r8 = t45;

    // 0x141a31218: xor r8, rdi
    r8 = t46;

    // 0x141a3121b: imul r8, rdx
    r8 = t47;

    // 0x141a3121f: xor r8, rax
    r8 = t48;

    // 0x141a3122c: xor rcx, r8
    rcx = t49;

    // 0x141a31231: or rcx, rsi
    rcx = t50;

    // 0x141a31234: sete dl
    rdx = t51;

    // 0x141a31241: mov rdi, r10
    rdi = v4727;

    // 0x141a31244: xor rdi, rsi
    rdi = t52;

    // 0x141a31247: imul rdi, rsi
    rdi = t53;

    // 0x141a3124b: mov rcx, rdi
    rcx = v5007;

    // 0x141a3124e: shr rcx, 0x3c
    rcx = t54;

    // 0x141a31252: mov r8, rdi
    r8 = v5007;

    // 0x141a31255: shr r8, 0x20
    r8 = t55;

    // 0x141a31259: shr r8, cl
    r8 = t56;

    // 0x141a3125c: xor r8, rdi
    r8 = t57;

    // 0x141a3125f: imul r8, rsi
    r8 = t58;

    // 0x141a31263: xor r8, rax
    r8 = t59;

    // 0x141a31278: sete al
    rax = t60;

    // 0x141a3127b: and eax, edx
    rax = t61;

    // 0x141a3127d: mov r10, rax
    r10 = v5069;

    // 0x141a31291: mov rax, qword ptr [rbp - 0x78]
    rax = v3802;

    // 0x141a31295: mov rdi, rax
    rdi = v5091;

    // 0x141a31298: xor rdi, rsi
    rdi = v5089;

    // 0x141a3129f: mov rcx, rdi
    rcx = v5102;

    // 0x141a312a6: mov rdx, rdi
    rdx = v5102;

    // 0x141a312ba: mov r9, rax
    r9 = v5091;

    // 0x141a312bd: mov rbx, rax
    rbx = v5091;

    // 0x141a312c0: xor r9, r8
    r9 = v5131;

    // 0x141a312c7: mov rcx, r9
    rcx = v5144;

    // 0x141a312ce: mov rax, r9
    rax = v5144;

    // 0x141a31300: mov rdi, rbx
    rdi = v5135;

    // 0x141a31303: mov r15, rbx
    r15 = v5135;

    // 0x141a31306: xor rdi, rdx
    rdi = v5211;

    // 0x141a3130d: mov rcx, rdi
    rcx = v5224;

    // 0x141a31314: mov r8, rdi
    r8 = v5224;

    // 0x141a31335: imul r13, r10
    r13 = t62;

    // 0x141a3133c: mov r9, r11
    r9 = v4351;

    // 0x141a31350: sub rdx, r13
    rdx = t63;

    // 0x141a31367: mov rdi, r15
    rdi = v5215;

    // 0x141a3136a: xor rdi, rsi
    rdi = v5329;

    // 0x141a31371: mov rcx, rdi
    rcx = v5340;

    // 0x141a31378: mov r8, rdi
    r8 = v5340;

    // 0x141a313ac: mov r11, rsi
    r11 = v5412;

    // 0x141a313bd: mov rdi, r15
    rdi = v5215;

    // 0x141a313c0: xor rdi, rsi
    rdi = v5432;

    // 0x141a313c7: mov rcx, rdi
    rcx = v5443;

    // 0x141a313ce: mov r8, rdi
    r8 = v5443;

    // 0x141a313e9: add rdx, r13
    rdx = v5280;

    // 0x141a313ec: mov rcx, r8
    rcx = v5483;

    // 0x141a313ef: sub rcx, rdx
    rcx = t64;

    // 0x141a313fc: add r8, rcx
    r8 = t65;

    // 0x141a31410: mov rax, qword ptr [rbp - 0x48]
    rax = v3124;

    // 0x141a31414: xor rax, rsi
    rax = v5547;

    // 0x141a3141b: mov rcx, rax
    rcx = v5558;

    // 0x141a31422: mov rdi, rax
    rdi = v5558;

    // 0x141a3143b: add r8, rdx
    r8 = v5501;

    // 0x141a3143e: sub rdi, r8
    rdi = t66;

    // 0x141a3144b: add r11, rdi
    r11 = t67;

    // 0x141a31458: mov rsi, r15
    rsi = v5215;

    // 0x141a3145b: xor rsi, rdx
    rsi = v5635;

    // 0x141a31462: mov rcx, rsi
    rcx = v5646;

    // 0x141a31469: mov rax, rsi
    rax = v5646;

    // 0x141a31481: mov rsi, rax
    rsi = v5686;

    // 0x141a3148c: mov r10, qword ptr [rbp - 0x18]
    r10 = v2862;

    // 0x141a31496: lea r15, [r8 + r11]
    r15 = v5609;

    // 0x141a314a4: sub rdx, r15
    rdx = t68;

    // 0x141a314b2: mov rcx, rsi
    rcx = v5693;

    // 0x141a314b5: sub rcx, r8
    rcx = t69;

    // 0x141a314b8: sub rcx, r11
    rcx = v5752;

    // 0x141a314bb: sub rcx, rdx
    rcx = v5760;

    // 0x141a314c8: add rsi, rcx
    rsi = t70;

    // 0x141a314d5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3018;

    // 0x141a314dc: mov rbx, r9
    rbx = v5788;

    // 0x141a314df: xor rbx, rdi
    rbx = t71;

    // 0x141a314e2: imul rbx, rdi
    rbx = t72;

    // 0x141a314e6: mov rcx, rbx
    rcx = v5799;

    // 0x141a314e9: shr rcx, 0x3c
    rcx = t73;

    // 0x141a314ed: mov r14, rbx
    r14 = v5799;

    // 0x141a314f0: shr r14, 0x20
    r14 = t74;

    // 0x141a314f4: shr r14, cl
    r14 = t75;

    // 0x141a31501: mov rax, r9
    rax = v5788;

    // 0x141a31504: xor rax, r12
    rax = t76;

    // 0x141a31507: imul rax, r12
    rax = t77;

    // 0x141a3150b: mov rcx, rax
    rcx = v5839;

    // 0x141a3150e: shr rcx, 0x3c
    rcx = t78;

    // 0x141a31512: mov r13, rax
    r13 = v5839;

    // 0x141a31515: shr r13, 0x20
    r13 = t79;

    // 0x141a31519: shr r13, cl
    r13 = t80;

    // 0x141a3151c: xor r14, rbx
    r14 = t81;

    // 0x141a3151f: imul r14, rdi
    r14 = t82;

    // 0x141a31523: xor r13, rax
    r13 = t83;

    // 0x141a31526: imul r13, r12
    r13 = t84;

    // 0x141a3152a: xor r13, r14
    r13 = t85;

    // 0x141a31537: xor rdi, r13
    rdi = t86;

    // 0x141a31544: mov rbx, r9
    rbx = v5788;

    // 0x141a31547: xor rbx, rax
    rbx = t87;

    // 0x141a3154a: imul rbx, rax
    rbx = t88;

    // 0x141a3154e: mov rcx, rbx
    rcx = v5917;

    // 0x141a31551: shr rcx, 0x3c
    rcx = t89;

    // 0x141a31555: mov r12, rbx
    r12 = v5917;

    // 0x141a31558: shr r12, 0x20
    r12 = t90;

    // 0x141a3155c: shr r12, cl
    r12 = t91;

    // 0x141a3155f: xor r12, rbx
    r12 = t92;

    // 0x141a31562: imul r12, rax
    r12 = t93;

    // 0x141a31566: xor r12, r14
    r12 = t94;

    // 0x141a31573: xor r13, r12
    r13 = t95;

    // 0x141a31580: mov rbx, r9
    rbx = v5788;

    // 0x141a31583: xor rbx, rax
    rbx = t96;

    // 0x141a31586: imul rbx, rax
    rbx = t97;

    // 0x141a3158a: mov rcx, rbx
    rcx = v5984;

    // 0x141a3158d: shr rcx, 0x3c
    rcx = t98;

    // 0x141a31591: mov r12, rbx
    r12 = v5984;

    // 0x141a31594: shr r12, 0x20
    r12 = t99;

    // 0x141a31598: shr r12, cl
    r12 = t100;

    // 0x141a3159b: or r13, rdi
    r13 = t101;

    // 0x141a3159e: xor r12, rbx
    r12 = t102;

    // 0x141a315a1: imul r12, rax
    r12 = t103;

    // 0x141a315a5: xor r12, r14
    r12 = t104;

    // 0x141a315b2: xor rax, r12
    rax = t105;

    // 0x141a315b5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4179;

    // 0x141a315c0: mov r12, rcx
    r12 = v6049;

    // 0x141a315c7: or rax, r13
    rax = t106;

    // 0x141a315cf: sete al
    rax = t107;

    // 0x141a315d5: mov r10, rax
    r10 = v6084;

    // 0x141a315e2: mov rdi, r9
    rdi = v5788;

    // 0x141a315e5: xor rdi, rax
    rdi = t108;

    // 0x141a315e8: imul rdi, rax
    rdi = t109;

    // 0x141a315ec: mov rcx, rdi
    rcx = v6104;

    // 0x141a315ef: shr rcx, 0x3c
    rcx = t110;

    // 0x141a315f3: mov r13, rdi
    r13 = v6104;

    // 0x141a315f6: shr r13, 0x20
    r13 = t111;

    // 0x141a315fa: shr r13, cl
    r13 = t112;

    // 0x141a315fd: xor r13, rdi
    r13 = t113;

    // 0x141a31600: imul r13, rax
    r13 = t114;

    // 0x141a31604: xor r13, r14
    r13 = t115;

    // 0x141a31607: mov rax, r13
    rax = v6144;

    // 0x141a3160a: sub rax, r8
    rax = t116;

    // 0x141a3160d: sub rax, r11
    rax = v6153;

    // 0x141a31610: sub rax, rdx
    rax = v6161;

    // 0x141a31613: sub rax, rsi
    rax = v6169;

    // 0x141a31620: add rcx, rax
    rcx = t117;

    // 0x141a31623: add r15, qword ptr [rbp - 0x88]
    r15 = t118;

    // 0x141a3162a: add r15, rdx
    r15 = v6195;

    // 0x141a3162d: add r15, rsi
    r15 = v6203;

    // 0x141a3163a: add rax, r15
    rax = t119;

    // 0x141a31641: mov r15, r10
    r15 = v6091;

    // 0x141a31648: add rax, rcx
    rax = v6221;

    // 0x141a31659: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2820;

    // 0x141a31660: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x141a31664: sub r9, rsi
    r9 = t120;

    // 0x141a31667: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5288;

    // 0x141a3166b: or rcx, qword ptr [rbp - 0x38]
    rcx = v5412;

    // 0x141a3167d: lea rdx, [r9 + rax]
    rdx = t121;

    // 0x141a31687: mov r10, rdi
    r10 = v6267;

    // 0x141a31690: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4237;

    // 0x141a31697: mov rdi, r11
    rdi = v6333;

    // 0x141a3169d: sub rax, rdx
    rax = v6306;

    // 0x141a316a0: mov r8, rax
    r8 = v6344;

    // 0x141a316a6: add rdi, r8
    rdi = v6354;

    // 0x141a316b2: mov r14, r11
    r14 = v6333;

    // 0x141a316b8: add r14, r8
    r14 = v6354;

    // 0x141a316bb: add rax, r9
    rax = t122;

    // 0x141a316be: add rdx, rsi
    rdx = v6269;

    // 0x141a316c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5529;

    // 0x141a316c9: sub r14, rdi
    r14 = v6396;

    // 0x141a316cc: sub rax, rdi
    rax = v6404;

    // 0x141a316cf: add rdx, rdi
    rdx = v6412;

    // 0x141a316d2: mov r8, qword ptr [rbp - 0x10]
    r8 = v5733;

    // 0x141a316da: sub rax, r14
    rax = v6434;

    // 0x141a316dd: add rdx, r14
    rdx = v6442;

    // 0x141a316ed: or r12, r15
    r12 = v6233;

    // 0x141a316f4: mov r15, r12
    r15 = v6482;

    // 0x141a316f7: add rbx, rax
    rbx = v6474;

    // 0x141a31707: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2992;

    // 0x141a3170e: sub rax, rsi
    rax = t123;

    // 0x141a3171b: add rdx, rax
    rdx = t124;

    // 0x141a3172f: sub rax, rsi
    rax = t125;

    // 0x141a31732: mov rcx, rsi
    rcx = v6512;

    // 0x141a31735: sub rax, rdx
    rax = v6545;

    // 0x141a31742: add r9, rax
    r9 = t126;

    // 0x141a31749: add r9, rdx
    r9 = v6532;

    // 0x141a3174c: add rcx, r9
    rcx = v6553;

    // 0x141a3175a: add r9, rcx
    r9 = v6585;

    // 0x141a3175d: or r15, r8
    r15 = v6450;

    // 0x141a3176a: mov rax, qword ptr [rbp - 0x80]
    rax = v3005;

    // 0x141a3176e: imul r10, rax
    r10 = t127;

    // 0x141a31776: add r10, rax
    r10 = v6633;

    // 0x141a31779: mov rdx, r11
    rdx = v6333;

    // 0x141a3177c: mov r8, r11
    r8 = v6333;

    // 0x141a31798: and r12, rcx
    r12 = v6673;

    // 0x141a317b6: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3057;

    // 0x141a317bd: sub rcx, r11
    rcx = t128;

    // 0x141a317c0: add rcx, rax
    rcx = v6747;

    // 0x141a317c3: mov rax, rdx
    rax = v6651;

    // 0x141a317c6: mov r12, qword ptr [rbp - 0x108]
    r12 = v3083;

    // 0x141a317cd: or rax, r12
    rax = v6765;

    // 0x141a317d0: lea r14, [rdx + r12]
    r14 = v6765;

    // 0x141a317d4: mov r8, r14
    r8 = v6774;

    // 0x141a317e9: mov rsi, r12
    rsi = v6765;

    // 0x141a317ec: and rsi, rdi
    rsi = t129;

    // 0x141a317ef: and r8, rdi
    r8 = t130;

    // 0x141a317f6: shr r12, 0x26
    r12 = t131;

    // 0x141a317fc: or eax, r12d
    rax = t132;

    // 0x141a31802: adc edx, r12d
    rdx = t133;

    // 0x141a3180b: sbb edx, eax
    rdx = t134;

    // 0x141a3180d: shl rdx, 0x26
    rdx = t135;

    // 0x141a31811: sub r14, r11
    r14 = t128;

    // 0x141a31814: add r14, rdx
    r14 = t136;

    // 0x141a31817: sub r14, rcx
    r14 = v6888;

    // 0x141a3181f: add r14, rcx
    r14 = v6786;

    // 0x141a31822: add r11, r14
    r11 = v6745;

    // 0x141a3182d: add r14, r11
    r14 = v6916;

    // 0x141a3183a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2820;

    // 0x141a31841: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3070;

    // 0x141a31858: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3311;

    // 0x141a3185f: or rdx, qword ptr [rbp - 0x118]
    rdx = v2924;

    // 0x141a31866: or rdx, qword ptr [rbp - 0xe8]
    rdx = v6977;

    // 0x141a3186d: or rdx, qword ptr [rbp - 0xf0]
    rdx = v6984;

    // 0x141a31874: or rdx, r15
    rdx = v6991;

    // 0x141a31877: imul rdx, rcx
    rdx = v6967;

    // 0x141a3188b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4146;

    // 0x141a31892: or rdi, qword ptr [rbp - 0xc8]
    rdi = v3911;

    // 0x141a3189d: mov r8, qword ptr [rbp - 0x120]
    r8 = v3096;

    // 0x141a318a4: mov rdx, r8
    rdx = v7040;

    // 0x141a318a7: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3802;

    // 0x141a318ab: sub rdx, rsi
    rdx = v7042;

    // 0x141a318b5: or rdi, qword ptr [rbp - 0xd0]
    rdi = v4002;

    // 0x141a318bc: mov r12, qword ptr [rbp - 0xd8]
    r12 = v2673;

    // 0x141a318c3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6246;

    // 0x141a318f5: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6091;

    // 0x141a318fb: imul rax, rdx
    rax = v7046;

    // 0x141a318ff: add rax, rsi
    rax = v7167;

    // 0x141a3190a: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3109;

    // 0x141a31911: sub rdx, r8
    rdx = t137;

    // 0x141a31914: mov r9, r8
    r9 = v7040;

    // 0x141a31921: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5069;

    // 0x141a31928: imul rcx, r11
    rcx = t138;

    // 0x141a31936: add rax, rcx
    rax = t139;

    // 0x141a31939: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6288;

    // 0x141a31941: mov r8, rdx
    r8 = v7192;

    // 0x141a31948: sub rcx, rax
    rcx = v7206;

    // 0x141a31955: add rdx, rcx
    rdx = t140;

    // 0x141a31958: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5529;

    // 0x141a31960: mov r14, qword ptr [rbp - 0x10]
    r14 = v5733;

    // 0x141a31964: or rdi, r14
    rdi = v7256;

    // 0x141a31967: mov r10, qword ptr [rbp - 0x50]
    r10 = v4387;

    // 0x141a3196b: sub r10, r9
    r10 = t141;

    // 0x141a3196e: sub r10, rsi
    r10 = v7267;

    // 0x141a31975: lea rdi, [rsi + r9]
    rdi = v7200;

    // 0x141a31979: sub r8, rsi
    r8 = v7226;

    // 0x141a3197c: mov rsi, r8
    rsi = v7289;

    // 0x141a3197f: add rdi, r10
    rdi = v7287;

    // 0x141a31982: sub rsi, r10
    rsi = v7297;

    // 0x141a3198a: add rsi, rdi
    rsi = v7299;

    // 0x141a319ab: sub r13, rsi
    r13 = v6144;

    // 0x141a319ae: mov r9, qword ptr [rbp - 0x88]
    r9 = v2792;

    // 0x141a319b5: add rsi, r9
    rsi = v7360;

    // 0x141a319c5: mov r10, qword ptr [rbp - 0x60]
    r10 = v6049;

    // 0x141a319cd: sub r13, rdi
    r13 = v7352;

    // 0x141a319da: add r8, r13
    r8 = t142;

    // 0x141a319dd: add rdi, rsi
    rdi = v7362;

    // 0x141a319f1: add rsi, r8
    rsi = v7414;

    // 0x141a31a43: imul rsi, r11
    rsi = t143;

    // 0x141a31a47: sub rcx, rdx
    rcx = v7232;

    // 0x141a31a54: add rdi, rcx
    rdi = t144;

    // 0x141a31a5b: sub rcx, rdi
    rcx = v7506;

    // 0x141a31a68: add r8, rcx
    r8 = t145;

    // 0x141a31a6f: sub rcx, r8
    rcx = v7528;

    // 0x141a31a7c: add r9, rcx
    r9 = t146;

    // 0x141a31a83: add rsi, qword ptr [rbp - 0x68]
    rsi = t147;

    // 0x141a31a87: add rsi, rax
    rsi = v7572;

    // 0x141a31a8a: add rsi, rdx
    rsi = v7580;

    // 0x141a31a8d: add rsi, rdi
    rsi = v7588;

    // 0x141a31a90: add rsi, r8
    rsi = v7596;

    // 0x141a31a93: add rsi, r9
    rsi = v7604;

    // 0x141a31a96: add rsi, qword ptr [rbp - 0x18]
    rsi = t148;

    // 0x141a31aa4: add rax, rsi
    rax = t149;

    // 0x141a31aae: pop rbp
    rbp = v2057;

    // 0x1403b426c: mov rsp, r12
    rsp = v7070;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6495;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6616;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6643;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6936;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7019;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7171;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7319;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v7664;

    // 0x14001610f: mov r9, rcx
    r9 = v7664;

    // 0x140016116: mov r10, r9
    r10 = v7780;

    // 0x14001611d: mov rcx, r9
    rcx = v7780;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t150;

    // 0x1400bd968: mov rsi, rcx
    rsi = v7846;

    // 0x1400bd975: mov rdx, rcx
    rdx = v7846;

    // 0x1400bd97c: mov r15, rdx
    r15 = v7991;

    // 0x1400bd983: mov rcx, rdx
    rcx = v7991;

    // 0x1400bd99e: xor r15, rsi
    r15 = 0x53f62ec08cfb602f;

    // 0x1400bd9ac: neg r14
    r14 = 0x5128615e708b53aa;

    // 0x14014ff78: mov rsi, r8
    rsi = v8129;

    // 0x14014ff7b: mov rax, rcx
    rax = v8145;

    // 0x14014ff88: mov r10, rsi
    r10 = v8236;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8244;

    // 0x14014ff96: mov rcx, r10
    rcx = v8244;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8112;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v8138;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v8300;

    // 0x140097d90: push rbx
    rsp = 0x7fff001feeb0;

    // 0x140097d91: mov r9, rdx
    r9 = v8363;

    // 0x140097d94: mov rax, rcx
    rax = v8340;

    // 0x140097da1: mov r10, rcx
    r10 = v8340;

    // 0x140097da8: mov rsi, r10
    rsi = v8421;

    // 0x140097daf: mov rcx, r10
    rcx = v8421;

    // 0x140097db6: shr rsi, cl
    rsi = v8427;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v8476;

    // 0x140097e1c: mov rax, r10
    rax = v8513;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t151;
    *(uint8_t*)0x7fff001fee4e = t152;
    *(uint8_t*)0x7fff001fee4d = t153;
    *(uint8_t*)0x7fff001fee4c = t154;
    *(uint8_t*)0x7fff001fee4b = t155;
    *(uint8_t*)0x7fff001fee4a = t156;
    *(uint8_t*)0x7fff001fee49 = t157;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t158;
    *(uint8_t*)0x7fff001fee76 = t159;
    *(uint8_t*)0x7fff001fee75 = t160;
    *(uint8_t*)0x7fff001fee74 = t161;
    *(uint8_t*)0x7fff001fee73 = t162;
    *(uint8_t*)0x7fff001fee72 = t163;
    *(uint8_t*)0x7fff001fee71 = t164;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t165;
    *(uint8_t*)0x7fff001fee96 = t166;
    *(uint8_t*)0x7fff001fee95 = t167;
    *(uint8_t*)0x7fff001fee94 = t168;
    *(uint8_t*)0x7fff001fee93 = t169;
    *(uint8_t*)0x7fff001fee92 = t170;
    *(uint8_t*)0x7fff001fee91 = t171;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t172;
    *(uint8_t*)0x7fff001feece = t173;
    *(uint8_t*)0x7fff001feecd = t174;
    *(uint8_t*)0x7fff001feecc = t175;
    *(uint8_t*)0x7fff001feecb = t176;
    *(uint8_t*)0x7fff001feeca = t177;
    *(uint8_t*)0x7fff001feec9 = t178;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t179;
    *(uint8_t*)0x7fff001fee26 = t180;
    *(uint8_t*)0x7fff001fee25 = t181;
    *(uint8_t*)0x7fff001fee24 = t182;
    *(uint8_t*)0x7fff001fee23 = t183;
    *(uint8_t*)0x7fff001fee22 = t184;
    *(uint8_t*)0x7fff001fee21 = t185;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t186;
    *(uint8_t*)0x7fff001fef2e = t187;
    *(uint8_t*)0x7fff001fef2d = t188;
    *(uint8_t*)0x7fff001fef2c = t189;
    *(uint8_t*)0x7fff001fef2b = t190;
    *(uint8_t*)0x7fff001fef2a = t191;
    *(uint8_t*)0x7fff001fef29 = t192;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t193;
    *(uint8_t*)0x7fff001fef3e = t194;
    *(uint8_t*)0x7fff001fef3d = t195;
    *(uint8_t*)0x7fff001fef3c = t196;
    *(uint8_t*)0x7fff001fef3b = t197;
    *(uint8_t*)0x7fff001fef3a = t198;
    *(uint8_t*)0x7fff001fef39 = t199;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t200;
    *(uint8_t*)0x7fff001fef46 = t201;
    *(uint8_t*)0x7fff001fef45 = t202;
    *(uint8_t*)0x7fff001fef44 = t203;
    *(uint8_t*)0x7fff001fef43 = t204;
    *(uint8_t*)0x7fff001fef42 = t205;
    *(uint8_t*)0x7fff001fef41 = t206;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t207;
    *(uint8_t*)0x7fff001fef66 = t208;
    *(uint8_t*)0x7fff001fef65 = t209;
    *(uint8_t*)0x7fff001fef64 = t210;
    *(uint8_t*)0x7fff001fef63 = t211;
    *(uint8_t*)0x7fff001fef62 = t212;
    *(uint8_t*)0x7fff001fef61 = t213;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t214;
    *(uint8_t*)0x7fff001fef96 = t215;
    *(uint8_t*)0x7fff001fef95 = t216;
    *(uint8_t*)0x7fff001fef94 = t217;
    *(uint8_t*)0x7fff001fef93 = t218;
    *(uint8_t*)0x7fff001fef92 = t219;
    *(uint8_t*)0x7fff001fef91 = t220;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t221;
    *(uint8_t*)0x7fff001fef9e = t222;
    *(uint8_t*)0x7fff001fef9d = t223;
    *(uint8_t*)0x7fff001fef9c = t224;
    *(uint8_t*)0x7fff001fef9b = t225;
    *(uint8_t*)0x7fff001fef9a = t226;
    *(uint8_t*)0x7fff001fef99 = t227;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t228;
    *(uint8_t*)0x7fff001fefb6 = t229;
    *(uint8_t*)0x7fff001fefb5 = t230;
    *(uint8_t*)0x7fff001fefb4 = t231;
    *(uint8_t*)0x7fff001fefb3 = t232;
    *(uint8_t*)0x7fff001fefb2 = t233;
    *(uint8_t*)0x7fff001fefb1 = t234;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d6d60: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401938c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401938d6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a30aa6: push rbp
    *(uint8_t*)0x7fff001fee37 = t207;
    *(uint8_t*)0x7fff001fee36 = t208;
    *(uint8_t*)0x7fff001fee35 = t209;
    *(uint8_t*)0x7fff001fee34 = t210;
    *(uint8_t*)0x7fff001fee33 = t211;
    *(uint8_t*)0x7fff001fee32 = t212;
    *(uint8_t*)0x7fff001fee31 = t213;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a30ab5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x95;
    *(uint8_t*)0x7fff001fedae = 0xf4;
    *(uint8_t*)0x7fff001fedad = 0x3e;
    *(uint8_t*)0x7fff001fedac = 0x25;
    *(uint8_t*)0x7fff001fedab = 0x4e;
    *(uint8_t*)0x7fff001fedaa = 0xdc;
    *(uint8_t*)0x7fff001feda9 = 0xb3;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141a30ac1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t235;
    *(uint8_t*)0x7fff001fee06 = t236;
    *(uint8_t*)0x7fff001fee05 = t237;
    *(uint8_t*)0x7fff001fee04 = t238;
    *(uint8_t*)0x7fff001fee03 = t239;
    *(uint8_t*)0x7fff001fee02 = t240;
    *(uint8_t*)0x7fff001fee01 = t241;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x141a30aec: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa5bcc7b2130dfa65;

    // 0x141a30aef: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141a30aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa5bcc7b2130dfa66;

    // 0x141a30b09: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2862;

    // 0x141a30b19: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd0120ec42e25fdf8;

    // 0x141a30b20: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2894;

    // 0x141a30b30: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd0120ec42e25fdf7;

    // 0x141a30b3a: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2924;

    // 0x141a30b73: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t242;
    *(uint8_t*)0x7fff001fed56 = t243;
    *(uint8_t*)0x7fff001fed55 = t244;
    *(uint8_t*)0x7fff001fed54 = t245;
    *(uint8_t*)0x7fff001fed53 = t246;
    *(uint8_t*)0x7fff001fed52 = t247;
    *(uint8_t*)0x7fff001fed51 = t248;
    *(uint64_t*)0x7fff001fed50 = v2992;

    // 0x141a30b7f: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t249;
    *(uint8_t*)0x7fff001fedb6 = t250;
    *(uint8_t*)0x7fff001fedb5 = t251;
    *(uint8_t*)0x7fff001fedb4 = t252;
    *(uint8_t*)0x7fff001fedb3 = t253;
    *(uint8_t*)0x7fff001fedb2 = t254;
    *(uint8_t*)0x7fff001fedb1 = t255;
    *(uint64_t*)0x7fff001fedb0 = v3005;

    // 0x141a30b8b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t256;
    *(uint8_t*)0x7fff001fed7e = t257;
    *(uint8_t*)0x7fff001fed7d = t258;
    *(uint8_t*)0x7fff001fed7c = t259;
    *(uint8_t*)0x7fff001fed7b = t260;
    *(uint8_t*)0x7fff001fed7a = t261;
    *(uint8_t*)0x7fff001fed79 = t262;
    *(uint64_t*)0x7fff001fed78 = v3018;

    // 0x141a30b9a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3031;

    // 0x141a30ba6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3044;

    // 0x141a30bb2: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t263;
    *(uint8_t*)0x7fff001fed3e = t264;
    *(uint8_t*)0x7fff001fed3d = t265;
    *(uint8_t*)0x7fff001fed3c = t266;
    *(uint8_t*)0x7fff001fed3b = t267;
    *(uint8_t*)0x7fff001fed3a = t268;
    *(uint8_t*)0x7fff001fed39 = t269;
    *(uint64_t*)0x7fff001fed38 = v3057;

    // 0x141a30bc1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3070;

    // 0x141a30bd0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t270;
    *(uint8_t*)0x7fff001fed2e = t271;
    *(uint8_t*)0x7fff001fed2d = t272;
    *(uint8_t*)0x7fff001fed2c = t273;
    *(uint8_t*)0x7fff001fed2b = t274;
    *(uint8_t*)0x7fff001fed2a = t275;
    *(uint8_t*)0x7fff001fed29 = t276;
    *(uint64_t*)0x7fff001fed28 = v3083;

    // 0x141a30bdf: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t277;
    *(uint8_t*)0x7fff001fed16 = t278;
    *(uint8_t*)0x7fff001fed15 = t279;
    *(uint8_t*)0x7fff001fed14 = t280;
    *(uint8_t*)0x7fff001fed13 = t281;
    *(uint8_t*)0x7fff001fed12 = t282;
    *(uint8_t*)0x7fff001fed11 = t283;
    *(uint64_t*)0x7fff001fed10 = v3096;

    // 0x141a30bee: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t284;
    *(uint8_t*)0x7fff001fed0e = t285;
    *(uint8_t*)0x7fff001fed0d = t286;
    *(uint8_t*)0x7fff001fed0c = t287;
    *(uint8_t*)0x7fff001fed0b = t288;
    *(uint8_t*)0x7fff001fed0a = t289;
    *(uint8_t*)0x7fff001fed09 = t290;
    *(uint64_t*)0x7fff001fed08 = v3109;

    // 0x141a30c85: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3267;

    // 0x141a30ca1: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3311;

    // 0x141a30cb5: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3124;

    // 0x141a30cde: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3293;

    // 0x141a30cf6: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3422;

    // 0x141a30d43: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a30d4a: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3526;

    // 0x141a30d7d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3550;

    // 0x141a30db2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x31;
    *(uint8_t*)0x7fff001fedde = 0xe8;
    *(uint8_t*)0x7fff001feddd = 0xcd;
    *(uint8_t*)0x7fff001feddc = 0x68;
    *(uint8_t*)0x7fff001feddb = 0x20;
    *(uint8_t*)0x7fff001fedda = 0x6c;
    *(uint8_t*)0x7fff001fedd9 = 0x50;
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x141a30dd8: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141a30de9: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3717;

    // 0x141a30e98: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3911;

    // 0x141a30ece: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x38;
    *(uint8_t*)0x7fff001fed9e = 0x6c;
    *(uint8_t*)0x7fff001fed9d = 0x5b;
    *(uint8_t*)0x7fff001fed9c = 0x36;
    *(uint8_t*)0x7fff001fed9b = 0x8a;
    *(uint8_t*)0x7fff001fed9a = 0x2a;
    *(uint8_t*)0x7fff001fed99 = 0x9f;
    *(uint64_t*)0x7fff001fed98 = v3887;

    // 0x141a30ee2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4002;

    // 0x141a30f15: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3802;

    // 0x141a30f34: mov qword ptr [r13 + r10], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3802;

    // 0x141a30f50: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4146;

    // 0x141a30fa0: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4237;

    // 0x141a30ff4: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4179;

    // 0x141a31022: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4387;

    // 0x141a31147: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4704;

    // 0x141a31270: cmp r8, rax
    *(bytes<0>*)<sym> = t291;

    // 0x141a3127b: and eax, edx
    *(bytes<0>*)<sym> = t292;

    // 0x141a31280: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t293;
    *(uint8_t*)0x7fff001fed8e = t294;
    *(uint8_t*)0x7fff001fed8d = t295;
    *(uint8_t*)0x7fff001fed8c = t296;
    *(uint8_t*)0x7fff001fed8b = t297;
    *(uint8_t*)0x7fff001fed8a = t298;
    *(uint8_t*)0x7fff001fed89 = t299;
    *(uint64_t*)0x7fff001fed88 = v5069;

    // 0x141a31342: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5288;

    // 0x141a3139b: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x11afb986860ba349;

    // 0x141a313af: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5412;

    // 0x141a313e2: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x6;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0x56;
    *(uint8_t*)0x7fff001fed94 = 0x42;
    *(uint8_t*)0x7fff001fed93 = 0x6a;
    *(uint8_t*)0x7fff001fed92 = 0x40;
    *(uint8_t*)0x7fff001fed91 = 0x9d;
    *(uint64_t*)0x7fff001fed90 = v5483;

    // 0x141a31402: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5529;

    // 0x141a31484: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x38;
    *(uint8_t*)0x7fff001fedee = 0x67;
    *(uint8_t*)0x7fff001feded = 0x5c;
    *(uint8_t*)0x7fff001fedec = 0xbb;
    *(uint8_t*)0x7fff001fedeb = 0xbb;
    *(uint8_t*)0x7fff001fedea = 0x99;
    *(uint8_t*)0x7fff001fede9 = 0xed;
    *(uint64_t*)0x7fff001fede8 = v5686;

    // 0x141a314aa: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5733;

    // 0x141a315c3: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6049;

    // 0x141a31644: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6091;

    // 0x141a3164b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t300;
    *(uint8_t*)0x7fff001fee1e = t301;
    *(uint8_t*)0x7fff001fee1d = t302;
    *(uint8_t*)0x7fff001fee1c = t303;
    *(uint8_t*)0x7fff001fee1b = t304;
    *(uint8_t*)0x7fff001fee1a = t305;
    *(uint8_t*)0x7fff001fee19 = t306;
    *(uint64_t*)0x7fff001fee18 = v6246;

    // 0x141a3166f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6288;

    // 0x141a31752: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6482;

    // 0x141a3179d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a317a9: cmp r12, rcx
    *(bytes<0>*)<sym> = v6675;

    // 0x141a317fc: or eax, r12d
    *(bytes<0>*)<sym> = t307;

    // 0x141a317ff: cmp r8, rsi
    *(bytes<0>*)<sym> = t308;

    // 0x141a31802: adc edx, r12d
    *(bytes<0>*)<sym> = t309;

    // 0x141a31808: cmp r8, r14
    *(bytes<0>*)<sym> = v6801;

    // 0x141a3180b: sbb edx, eax
    *(bytes<0>*)<sym> = t310;

    // 0x141a318c7: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t311;
    *(uint8_t*)0x7fff001fee46 = t312;
    *(uint8_t*)0x7fff001fee45 = t313;
    *(uint8_t*)0x7fff001fee44 = t314;
    *(uint8_t*)0x7fff001fee43 = t315;
    *(uint8_t*)0x7fff001fee42 = t316;
    *(uint8_t*)0x7fff001fee41 = t317;
    *(uint64_t*)0x7fff001fee40 = v7072;

    // 0x141a318cb: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x9c;
    *(uint8_t*)0x7fff001fee4e = 0xe5;
    *(uint8_t*)0x7fff001fee4d = 0x8b;
    *(uint8_t*)0x7fff001fee4c = 0x5a;
    *(uint8_t*)0x7fff001fee4b = 0x2d;
    *(uint8_t*)0x7fff001fee4a = 0x6f;
    *(uint8_t*)0x7fff001fee49 = 0xf5;
    *(uint64_t*)0x7fff001fee48 = v6495;

    // 0x141a318d0: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
    *(uint64_t*)0x7fff001fee70 = v6616;

    // 0x141a318d5: mov qword ptr [r12 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
    *(uint64_t*)0x7fff001fee90 = v6643;

    // 0x141a318da: mov qword ptr [r12 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v6936;

    // 0x141a318e2: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7019;

    // 0x141a31902: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t339;
    *(uint8_t*)0x7fff001fef96 = t340;
    *(uint8_t*)0x7fff001fef95 = t341;
    *(uint8_t*)0x7fff001fef94 = t342;
    *(uint8_t*)0x7fff001fef93 = t343;
    *(uint8_t*)0x7fff001fef92 = t344;
    *(uint8_t*)0x7fff001fef91 = t345;
    *(uint64_t*)0x7fff001fef90 = v7171;

    // 0x141a3198d: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
    *(uint64_t*)0x7fff001fefb0 = v7319;

    // 0x141a319f4: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x1e;
    *(uint8_t*)0x7fff001fefde = 0x7b;
    *(uint8_t*)0x7fff001fefdd = 0x5a;
    *(uint8_t*)0x7fff001fefdc = 0x89;
    *(uint8_t*)0x7fff001fefdb = 0xa3;
    *(uint8_t*)0x7fff001fefda = 0xa0;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v7426;

    // 0x141a31a06: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = 0x2b;
    *(uint8_t*)0x7fff001fefe6 = 0x9b;
    *(uint8_t*)0x7fff001fefe5 = 0xb0;
    *(uint8_t*)0x7fff001fefe4 = 0xb;
    *(uint8_t*)0x7fff001fefe3 = 0xda;
    *(uint8_t*)0x7fff001fefe2 = 0xba;
    *(uint8_t*)0x7fff001fefe1 = 0xb0;
    *(uint64_t*)0x7fff001fefe0 = v7445;

    // 0x141a31a18: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v7458;

    // 0x141a31a31: mov qword ptr [r12 + 0x1b0], rsi
    *(uint64_t*)0x7fff001feff0 = v7481;

    // 0x1403b426f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x42;
    *(uint64_t*)0x7fff001fee38 = 0x1403b4274;

    // 0x1403b427c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x42;
    *(uint64_t*)0x7fff001feff8 = 0x1403b4280;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t353;
    *(uint8_t*)0x7fff001feff6 = t354;
    *(uint8_t*)0x7fff001feff5 = t355;
    *(uint8_t*)0x7fff001feff4 = t356;
    *(uint8_t*)0x7fff001feff3 = t357;
    *(uint8_t*)0x7fff001feff2 = t358;
    *(uint8_t*)0x7fff001feff1 = t359;
    *(uint64_t*)0x7fff001feff0 = v7684;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t360;
    *(uint8_t*)0x7fff001fefee = t361;
    *(uint8_t*)0x7fff001fefed = t362;
    *(uint8_t*)0x7fff001fefec = t363;
    *(uint8_t*)0x7fff001fefeb = t364;
    *(uint8_t*)0x7fff001fefea = t365;
    *(uint8_t*)0x7fff001fefe9 = t366;
    *(uint64_t*)0x7fff001fefe8 = v7714;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0x1400bd958: push r15
    *(uint8_t*)0x7fff001fefb7 = t367;
    *(uint8_t*)0x7fff001fefb6 = t368;
    *(uint8_t*)0x7fff001fefb5 = t369;
    *(uint8_t*)0x7fff001fefb4 = t370;
    *(uint8_t*)0x7fff001fefb3 = t371;
    *(uint8_t*)0x7fff001fefb2 = t372;
    *(uint8_t*)0x7fff001fefb1 = t373;
    *(uint64_t*)0x7fff001fefb0 = v7700;

    // 0x1400bd95a: push r14
    *(uint8_t*)0x7fff001fefaf = t374;
    *(uint8_t*)0x7fff001fefae = t375;
    *(uint8_t*)0x7fff001fefad = t376;
    *(uint8_t*)0x7fff001fefac = t377;
    *(uint8_t*)0x7fff001fefab = t378;
    *(uint8_t*)0x7fff001fefaa = t379;
    *(uint8_t*)0x7fff001fefa9 = t380;
    *(uint64_t*)0x7fff001fefa8 = v7676;

    // 0x1400bd95c: push r13
    *(uint8_t*)0x7fff001fefa7 = t381;
    *(uint8_t*)0x7fff001fefa6 = t382;
    *(uint8_t*)0x7fff001fefa5 = t383;
    *(uint8_t*)0x7fff001fefa4 = t384;
    *(uint8_t*)0x7fff001fefa3 = t385;
    *(uint8_t*)0x7fff001fefa2 = t386;
    *(uint8_t*)0x7fff001fefa1 = t387;
    *(uint64_t*)0x7fff001fefa0 = v7698;

    // 0x1400bd95e: push r12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x60;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x4;
    *(uint64_t*)0x7fff001fef98 = v7674;

    // 0x1400bd960: push rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7829;

    // 0x1400bd961: push rdi
    *(uint8_t*)0x7fff001fef8f = t388;
    *(uint8_t*)0x7fff001fef8e = t389;
    *(uint8_t*)0x7fff001fef8d = t390;
    *(uint8_t*)0x7fff001fef8c = t391;
    *(uint8_t*)0x7fff001fef8b = t392;
    *(uint8_t*)0x7fff001fef8a = t393;
    *(uint8_t*)0x7fff001fef89 = t394;
    *(uint64_t*)0x7fff001fef88 = v7716;

    // 0x1400bd962: push rbp
    *(uint8_t*)0x7fff001fef87 = t395;
    *(uint8_t*)0x7fff001fef86 = t396;
    *(uint8_t*)0x7fff001fef85 = t397;
    *(uint8_t*)0x7fff001fef84 = t398;
    *(uint8_t*)0x7fff001fef83 = t399;
    *(uint8_t*)0x7fff001fef82 = t400;
    *(uint8_t*)0x7fff001fef81 = t401;
    *(uint64_t*)0x7fff001fef80 = v7706;

    // 0x1400bd963: push rbx
    *(uint8_t*)0x7fff001fef7f = t360;
    *(uint8_t*)0x7fff001fef7e = t361;
    *(uint8_t*)0x7fff001fef7d = t362;
    *(uint8_t*)0x7fff001fef7c = t363;
    *(uint8_t*)0x7fff001fef7b = t364;
    *(uint8_t*)0x7fff001fef7a = t365;
    *(uint8_t*)0x7fff001fef79 = t366;
    *(uint64_t*)0x7fff001fef78 = v7827;

    // 0x1400bd9be: cmp ecx, 0xe2eaae55
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400bda49: call r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x40;
    *(uint8_t*)0x7fff001fef1a = 0xb;
    *(uint8_t*)0x7fff001fef19 = 0xda;
    *(uint64_t*)0x7fff001fef18 = 0x1400bda4c;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef17 = 0x51;
    *(uint8_t*)0x7fff001fef16 = 0x28;
    *(uint8_t*)0x7fff001fef15 = 0x61;
    *(uint8_t*)0x7fff001fef14 = 0x5e;
    *(uint8_t*)0x7fff001fef13 = 0x70;
    *(uint8_t*)0x7fff001fef12 = 0x8b;
    *(uint8_t*)0x7fff001fef11 = 0x53;
    *(uint64_t*)0x7fff001fef10 = v8046;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef0f = 0x2;
    *(uint8_t*)0x7fff001fef0e = 0xdb;
    *(uint8_t*)0x7fff001fef0d = 0xe5;
    *(uint8_t*)0x7fff001fef0c = 0xfd;
    *(uint8_t*)0x7fff001fef0b = 0xbf;
    *(uint8_t*)0x7fff001fef0a = 0x8b;
    *(uint8_t*)0x7fff001fef09 = 0x5f;
    *(uint64_t*)0x7fff001fef08 = v7985;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef07 = t388;
    *(uint8_t*)0x7fff001fef06 = t389;
    *(uint8_t*)0x7fff001fef05 = t390;
    *(uint8_t*)0x7fff001fef04 = t391;
    *(uint8_t*)0x7fff001fef03 = t392;
    *(uint8_t*)0x7fff001fef02 = t393;
    *(uint8_t*)0x7fff001fef01 = t394;
    *(uint64_t*)0x7fff001fef00 = v7716;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x1d;
    *(uint8_t*)0x7fff001feefa = 0x15;
    *(uint8_t*)0x7fff001feef9 = 0x51;
    *(uint64_t*)0x7fff001feef8 = v8056;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x15;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001feec7 = 0x6e;
    *(uint8_t*)0x7fff001feec6 = 0xe;
    *(uint8_t*)0x7fff001feec5 = 0xf6;
    *(uint8_t*)0x7fff001feec4 = 0x51;
    *(uint8_t*)0x7fff001feec3 = 0x5c;
    *(uint8_t*)0x7fff001feec2 = 0x70;
    *(uint8_t*)0x7fff001feec1 = 0x10;
    *(uint64_t*)0x7fff001feec0 = v8236;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8273;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001feeb7 = 0x16;
    *(uint8_t*)0x7fff001feeb6 = 0xe1;
    *(uint8_t*)0x7fff001feeb5 = 0x72;
    *(uint8_t*)0x7fff001feeb4 = 0x3a;
    *(uint8_t*)0x7fff001feeb3 = 0xc;
    *(uint8_t*)0x7fff001feeb2 = 0x47;
    *(uint8_t*)0x7fff001feeb1 = 0x6b;
    *(uint64_t*)0x7fff001feeb0 = v8286;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
