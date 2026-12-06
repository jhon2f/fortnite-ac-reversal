# Devirtualized pseudocode — chain driver_1403c6598

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6598` |
| seed | `0x83a10c6031eb650d` |
| insns_emulated | `4000` |
| expected_insns | `945` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1762` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 885 |
| raw mem_writes | 7242 |
| stmts after lifting | 8127 |
| constant-only writes before fold | 7422 |
| constant-only writes after fold  | 7422 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 6664 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1764
```

## CSE common sub-expressions

```
    t1 = (v2901 - v3142)
    t2 = (v4516 ^ v4512)
    t3 = (v4518 * v4512)
    t4 = (v4529 >> 0x3c)
    t5 = (v4538 >> 0x20)
    t6 = (v4540 >> (zext<64>(extract<7:0>(v4531)) & 0x3f))
    t7 = (v4547 ^ v4525)
    t8 = (v4566 * v4512)
    t9 = (v4579 ^ v4577)
   t10 = (v4581 * v4577)
   t11 = (v4592 >> 0x3c)
   t12 = (v4601 >> 0x20)
   t13 = (v4603 >> (zext<64>(extract<7:0>(v4594)) & 0x3f))
   t14 = (v4610 ^ v4588)
   t15 = (v4617 * v4577)
   t16 = (v4573 ^ v4624)
   t17 = concat(0x0, ((v4694 == 1) ? 0x1 : 0x0))
   t18 = (v4704 ^ v4702)
   t19 = (v4706 * v4702)
   t20 = (v4717 >> 0x3c)
   t21 = (v4726 >> 0x20)
   t22 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
   t23 = (v4735 ^ v4713)
   t24 = (v4742 * v4702)
   t25 = (v4749 ^ v4624)
   t26 = concat(0x0, ((v4768 == 1) ? 0x1 : 0x0))
   t27 = (v4778 ^ v4776)
   t28 = (v4780 * v4776)
   t29 = (v4791 >> 0x3c)
   t30 = (v4800 >> 0x20)
   t31 = (v4802 >> (zext<64>(extract<7:0>(v4793)) & 0x3f))
   t32 = (v4809 ^ v4787)
   t33 = (v4816 * v4776)
   t34 = (v4823 ^ v4624)
   t35 = concat(0x0, ((v4842 == 1) ? 0x1 : 0x0))
   t36 = (v4852 ^ v4850)
   t37 = (v4854 * v4850)
   t38 = (v4865 >> 0x3c)
   t39 = (v4874 >> 0x20)
   t40 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
   t41 = (v4883 ^ v4861)
   t42 = (v4890 * v4850)
   t43 = (v4897 ^ v4624)
   t44 = (v4901 - v4558)
   t45 = (v4935 + v4916)
   t46 = zext<?>(v4945)
   t47 = concat(extract<63:8>(v4946), (((v4768 == 1) ? 0x1 : 0x0) & ((v4694 == 1) ? 0x1 : 0x0)))
   t48 = concat(extract<63:8>(v4946), ((((v4768 == 1) ? 0x1 : 0x0) & ((v4694 == 1) ? 0x1 : 0x0)) & ((v4842 == 1) ? 0x1 : 0x0)))
   t49 = zext<?>(v4963)
   t50 = zext<?>(v5552)
   t51 = zext<?>(v5557)
   t52 = zext<?>(v5565)
   t53 = zext<?>(v5574)
   t54 = zext<?>(v5579)
   t55 = (v5588 >> 0x18)
   t56 = (v5597 >> 0x18)
   t57 = zext<?>(v5606)
   t58 = zext<?>(v5616)
   t59 = zext<?>(v5619)
   t60 = zext<?>(v5627)
   t61 = zext<?>(v5635)
   t62 = (v5643 >> 0x19)
   t63 = (v5652 >> 0x19)
   t64 = zext<?>(v5661)
   t65 = zext<?>(v5664)
   t66 = zext<?>(v5672)
   t67 = concat(0x0, (((~(v5690) & ~(v5694)) == 1) ? 0x1 : 0x0))
   t68 = concat(0x0, (((~(v5707) & ~(v5711)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5715)
   t70 = zext<?>(v5726)
   t71 = zext<?>(v5734)
   t72 = zext<?>(v5743)
   t73 = zext<?>(v5752)
   t74 = (v5744 << 0x19)
   t75 = (v5636 | v5760)
   t76 = (v5774 >> 0x31)
   t77 = (v5783 >> 0x31)
   t78 = zext<?>(v5792)
   t79 = (v5550 >> 0x32)
   t80 = (v5807 >> 0x32)
   t81 = concat(0x0, (((~(v5825) & ~(v5829)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v5833)
   t83 = concat(0x0, ((v5854 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v5858)
   t85 = zext<?>(v5866)
   t86 = concat(0x0, (((~(v5883) & ~(v5887)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v5891)
   t88 = zext<?>(v5900)
   t89 = concat(0x0, ((v5921 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v5925)
   t91 = zext<?>(v5933)
   t92 = zext<?>(v5941)
   t93 = zext<?>(v5950)
   t94 = zext<?>(v5959)
   t95 = zext<?>(v5968)
   t96 = (v5977 & v5767)
   t97 = (v5969 << 0x32)
   t98 = (v5979 | v5986)
   t99 = (v6000 - v5993)
  t100 = (v5555 - v5993)
  t101 = (v6040 + v6050)
  t102 = (v6032 - v6050)
  t103 = concat(0x0, (((v4842 == 1) ? 0x1 : 0x0) & ((v4694 == 1) ? 0x1 : 0x0)))
  t104 = concat(0x0, ((((v4842 == 1) ? 0x1 : 0x0) & ((v4694 == 1) ? 0x1 : 0x0)) & ((v4768 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v6208)
  t106 = (v6891 - v5993)
  t107 = (v6901 + v5993)
  t108 = extract<63:56>(v2048)
  t109 = extract<55:48>(v2048)
  t110 = extract<47:40>(v2048)
  t111 = extract<39:32>(v2048)
  t112 = extract<31:24>(v2048)
  t113 = extract<23:16>(v2048)
  t114 = extract<15:8>(v2048)
  t115 = extract<63:56>(v2050)
  t116 = extract<55:48>(v2050)
  t117 = extract<47:40>(v2050)
  t118 = extract<39:32>(v2050)
  t119 = extract<31:24>(v2050)
  t120 = extract<23:16>(v2050)
  t121 = extract<15:8>(v2050)
  t122 = extract<63:56>(v2054)
  t123 = extract<55:48>(v2054)
  t124 = extract<47:40>(v2054)
  t125 = extract<39:32>(v2054)
  t126 = extract<31:24>(v2054)
  t127 = extract<23:16>(v2054)
  t128 = extract<15:8>(v2054)
  t129 = extract<63:56>(v2058)
  t130 = extract<55:48>(v2058)
  t131 = extract<47:40>(v2058)
  t132 = extract<39:32>(v2058)
  t133 = extract<31:24>(v2058)
  t134 = extract<23:16>(v2058)
  t135 = extract<15:8>(v2058)
  t136 = extract<63:56>(v2056)
  t137 = extract<55:48>(v2056)
  t138 = extract<47:40>(v2056)
  t139 = extract<39:32>(v2056)
  t140 = extract<31:24>(v2056)
  t141 = extract<23:16>(v2056)
  t142 = extract<15:8>(v2056)
  t143 = extract<63:56>(v2051)
  t144 = extract<55:48>(v2051)
  t145 = extract<47:40>(v2051)
  t146 = extract<39:32>(v2051)
  t147 = extract<31:24>(v2051)
  t148 = extract<23:16>(v2051)
  t149 = extract<15:8>(v2051)
  t150 = extract<63:56>(v2053)
  t151 = extract<55:48>(v2053)
  t152 = extract<47:40>(v2053)
  t153 = extract<39:32>(v2053)
  t154 = extract<31:24>(v2053)
  t155 = extract<23:16>(v2053)
  t156 = extract<15:8>(v2053)
  t157 = extract<63:56>(v2055)
  t158 = extract<55:48>(v2055)
  t159 = extract<47:40>(v2055)
  t160 = extract<39:32>(v2055)
  t161 = extract<31:24>(v2055)
  t162 = extract<23:16>(v2055)
  t163 = extract<15:8>(v2055)
  t164 = extract<63:56>(v2057)
  t165 = extract<55:48>(v2057)
  t166 = extract<47:40>(v2057)
  t167 = extract<39:32>(v2057)
  t168 = extract<31:24>(v2057)
  t169 = extract<23:16>(v2057)
  t170 = extract<15:8>(v2057)
  t171 = extract<63:56>(v2403)
  t172 = extract<55:48>(v2403)
  t173 = extract<47:40>(v2403)
  t174 = extract<39:32>(v2403)
  t175 = extract<31:24>(v2403)
  t176 = extract<23:16>(v2403)
  t177 = extract<15:8>(v2403)
  t178 = extract<63:56>(v2059)
  t179 = extract<55:48>(v2059)
  t180 = extract<47:40>(v2059)
  t181 = extract<39:32>(v2059)
  t182 = extract<31:24>(v2059)
  t183 = extract<23:16>(v2059)
  t184 = extract<15:8>(v2059)
  t185 = extract<63:56>(v2049)
  t186 = extract<55:48>(v2049)
  t187 = extract<47:40>(v2049)
  t188 = extract<39:32>(v2049)
  t189 = extract<31:24>(v2049)
  t190 = extract<23:16>(v2049)
  t191 = extract<15:8>(v2049)
  t192 = extract<63:56>(v2805)
  t193 = extract<55:48>(v2805)
  t194 = extract<47:40>(v2805)
  t195 = extract<39:32>(v2805)
  t196 = extract<31:24>(v2805)
  t197 = extract<23:16>(v2805)
  t198 = extract<15:8>(v2805)
  t199 = extract<63:56>(v2986)
  t200 = extract<55:48>(v2986)
  t201 = extract<47:40>(v2986)
  t202 = extract<39:32>(v2986)
  t203 = extract<31:24>(v2986)
  t204 = extract<23:16>(v2986)
  t205 = extract<15:8>(v2986)
  t206 = extract<63:56>(v3064)
  t207 = extract<55:48>(v3064)
  t208 = extract<47:40>(v3064)
  t209 = extract<39:32>(v3064)
  t210 = extract<31:24>(v3064)
  t211 = extract<23:16>(v3064)
  t212 = extract<15:8>(v3064)
  t213 = extract<63:56>(v3103)
  t214 = extract<55:48>(v3103)
  t215 = extract<47:40>(v3103)
  t216 = extract<39:32>(v3103)
  t217 = extract<31:24>(v3103)
  t218 = extract<23:16>(v3103)
  t219 = extract<15:8>(v3103)
  t220 = extract<63:56>(v3144)
  t221 = extract<55:48>(v3144)
  t222 = extract<47:40>(v3144)
  t223 = extract<39:32>(v3144)
  t224 = extract<31:24>(v3144)
  t225 = extract<23:16>(v3144)
  t226 = extract<15:8>(v3144)
  t227 = extract<63:56>(v3183)
  t228 = extract<55:48>(v3183)
  t229 = extract<47:40>(v3183)
  t230 = extract<39:32>(v3183)
  t231 = extract<31:24>(v3183)
  t232 = extract<23:16>(v3183)
  t233 = extract<15:8>(v3183)
  t234 = (v4679 - v4686)
  t235 = ((v4694 == 1) ? 0x1 : 0x0)
  t236 = (v4753 - v4760)
  t237 = ((v4768 == 1) ? 0x1 : 0x0)
  t238 = (v4827 - v4834)
  t239 = ((v4842 == 1) ? 0x1 : 0x0)
  t240 = extract<31:0>(v4770)
  t241 = ((((v4768 == 1) ? 0x1 : 0x0) & ((v4694 == 1) ? 0x1 : 0x0)) & ((v4842 == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v4962)
  t243 = extract<31:0>(v5550)
  t244 = (v5552 & extract<31:0>(v5555))
  t245 = (v5557 + v5557)
  t246 = extract<31:0>((v5550 + v5555))
  t247 = (v5574 - v5565)
  t248 = (extract<31:0>(v5590) & extract<31:0>(v5599))
  t249 = (v5616 & 0x1ffffff)
  t250 = (v5574 & 0x1ffffff)
  t251 = (v5579 & 0x1ffffff)
  t252 = extract<31:0>(v5654)
  t253 = (v5661 & 0x1ffffff)
  t254 = (extract<31:0>(v5654) + extract<31:0>(v5645))
  t255 = (v5619 - v5627)
  t256 = (v5635 - v5627)
  t257 = (v5672 + extract<31:0>(v5696))
  t258 = (v5715 & 0x1ffffff)
  t259 = (v5715 - v5606)
  t260 = (v5734 - extract<31:0>(v5713))
  t261 = (0x1ffffff & v5743)
  t262 = (extract<31:0>(v5776) & extract<31:0>(v5785))
  t263 = (v5664 - v5726)
  t264 = (extract<31:0>(v5645) + extract<31:0>(v5696))
  t265 = (v5833 & 0x1ffffff)
  t266 = (extract<31:0>(v5856) & extract<31:0>(v5696))
  t267 = (v5858 | extract<31:0>(v5831))
  t268 = (v5752 - v5726)
  t269 = (v5606 + extract<31:0>(v5713))
  t270 = -(v5891)
  t271 = (v5900 & 0x1ffffff)
  t272 = (extract<31:0>(v5923) & extract<31:0>(v5713))
  t273 = (v5925 | extract<31:0>(v5889))
  t274 = (v5933 + v5792)
  t275 = (extract<31:0>(v5809) + extract<31:0>(v5800))
  t276 = (v5950 + v5866)
  t277 = (v5959 - v5941)
  t278 = extract<63:56>(v6121)
  t279 = extract<55:48>(v6121)
  t280 = extract<47:40>(v6121)
  t281 = extract<39:32>(v6121)
  t282 = extract<31:24>(v6121)
  t283 = extract<23:16>(v6121)
  t284 = extract<15:8>(v6121)
  t285 = ((((v4842 == 1) ? 0x1 : 0x0) & ((v4694 == 1) ? 0x1 : 0x0)) & ((v4768 == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v6207)
  t287 = extract<63:56>(v6905)
  t288 = extract<55:48>(v6905)
  t289 = extract<47:40>(v6905)
  t290 = extract<39:32>(v6905)
  t291 = extract<31:24>(v6905)
  t292 = extract<23:16>(v6905)
  t293 = extract<15:8>(v6905)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a2db90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140697e33: mov rbp, rsp
    rbp = v2770;

    // 0x140697e3d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140697e45: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140697e4e: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140697e56: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140697ea4: mov r8, rdi
    r8 = v2886;

    // 0x140697eb5: mov rsi, rdi
    rsi = v2901;

    // 0x140697ebb: mov rax, rsi
    rax = v2905;

    // 0x140697ece: or r8, rbx
    r8 = v2848;

    // 0x140697ed8: add rdx, r9
    rdx = v2944;

    // 0x140697ef3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140697f3e: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140697f4a: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140697f59: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140697f68: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x140697f95: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x140697f9d: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x140697fc7: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x140698002: mov r10, rdi
    r10 = v2901;

    // 0x140698005: sub r10, rdx
    r10 = v3226;

    // 0x140698010: mov r10, rcx
    r10 = v3090;

    // 0x140698017: sub rdi, r9
    rdi = t1;

    // 0x140698050: imul r8, r13
    r8 = v3313;

    // 0x140698054: mov rdi, rsi
    rdi = v2905;

    // 0x140698074: add rdx, r9
    rdx = v3361;

    // 0x140698096: mov r12, r14
    r12 = v2820;

    // 0x1406980b9: imul rdi, r13
    rdi = v3426;

    // 0x1406980da: add rax, rdx
    rax = v3472;

    // 0x1406980f1: mov rsi, r8
    rsi = v3383;

    // 0x140698111: mov r9, rax
    r9 = v3542;

    // 0x14069812c: mov rdi, rax
    rdi = v3554;

    // 0x14069812f: xor rdi, rsi
    rdi = v3558;

    // 0x140698136: mov rcx, rdi
    rcx = v3569;

    // 0x14069813d: mov r8, rdi
    r8 = v3569;

    // 0x140698147: imul rdx, r13
    rdx = v3532;

    // 0x140698159: mov r14, r8
    r14 = v3628;

    // 0x140698166: mov rdi, rax
    rdi = v3554;

    // 0x140698169: xor rdi, rsi
    rdi = v3634;

    // 0x140698170: mov rcx, rdi
    rcx = v3645;

    // 0x140698177: mov rdx, rdi
    rdx = v3645;

    // 0x14069818b: mov r9, rax
    r9 = v3554;

    // 0x14069818e: xor r9, r8
    r9 = v3674;

    // 0x140698195: mov rcx, r9
    rcx = v3685;

    // 0x14069819c: mov r11, r9
    r11 = v3685;

    // 0x1406981f8: mov r9, rax
    r9 = v3554;

    // 0x1406981fb: xor r9, rdi
    r9 = v3800;

    // 0x140698202: mov rcx, r9
    rcx = v3822;

    // 0x140698209: mov r11, r9
    r11 = v3822;

    // 0x140698210: shr r11, cl
    r11 = v3837;

    // 0x14069824a: xor rax, r8
    rax = v3914;

    // 0x140698251: mov rcx, rax
    rcx = v3923;

    // 0x140698258: mov r11, rax
    r11 = v3923;

    // 0x14069828a: mov rax, rdx
    rax = v4007;

    // 0x140698297: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3272;

    // 0x14069829b: mov r8, rsi
    r8 = v4013;

    // 0x14069829e: xor r8, rdx
    r8 = v4011;

    // 0x1406982a5: mov rcx, r8
    rcx = v4024;

    // 0x1406982ac: mov r9, r8
    r9 = v4024;

    // 0x1406982cd: mov rdi, rsi
    rdi = v4013;

    // 0x1406982d0: xor rdi, rdx
    rdi = v4082;

    // 0x1406982d7: mov rcx, rdi
    rcx = v4093;

    // 0x1406982de: mov r8, rdi
    r8 = v4093;

    // 0x14069830a: sub rdi, r10
    rdi = v4157;

    // 0x140698317: imul rdi, rax
    rdi = v4159;

    // 0x14069833d: mov r8, rsi
    r8 = v4013;

    // 0x140698340: xor r8, rdx
    r8 = v4207;

    // 0x140698347: mov rcx, r8
    rcx = v4218;

    // 0x14069834e: mov r11, r8
    r11 = v4218;

    // 0x140698385: mov r8, rsi
    r8 = v4013;

    // 0x140698388: xor r8, rdx
    r8 = v4295;

    // 0x14069838f: mov rcx, r8
    rcx = v4306;

    // 0x140698396: mov r11, r8
    r11 = v4306;

    // 0x1406983d4: xor rsi, r8
    rsi = v4397;

    // 0x1406983db: mov rcx, rsi
    rcx = v4406;

    // 0x1406983e2: mov rax, rsi
    rax = v4406;

    // 0x1406983e9: shr rax, cl
    rax = v4421;

    // 0x1406983fd: add rdi, r10
    rdi = v4180;

    // 0x140698400: mov rcx, rax
    rcx = v4446;

    // 0x14069842a: mov r10, qword ptr [rbp - 0x28]
    r10 = v3064;

    // 0x14069842e: mov r9, r10
    r9 = v4514;

    // 0x140698431: xor r9, rdx
    r9 = t2;

    // 0x140698434: imul r9, rdx
    r9 = t3;

    // 0x140698438: mov rcx, r9
    rcx = v4525;

    // 0x14069843b: shr rcx, 0x3c
    rcx = t4;

    // 0x14069843f: mov rsi, r9
    rsi = v4525;

    // 0x140698442: shr rsi, 0x20
    rsi = t5;

    // 0x140698446: shr rsi, cl
    rsi = t6;

    // 0x14069844d: add r8, rdi
    r8 = v4464;

    // 0x140698450: xor rsi, r9
    rsi = t7;

    // 0x140698453: imul rsi, rdx
    rsi = t8;

    // 0x140698461: mov r9, r10
    r9 = v4514;

    // 0x140698464: xor r9, rdi
    r9 = t9;

    // 0x140698467: imul r9, rdi
    r9 = t10;

    // 0x14069846b: mov rcx, r9
    rcx = v4588;

    // 0x14069846e: shr rcx, 0x3c
    rcx = t11;

    // 0x140698472: mov rdx, r9
    rdx = v4588;

    // 0x140698475: shr rdx, 0x20
    rdx = t12;

    // 0x140698479: shr rdx, cl
    rdx = t13;

    // 0x14069847c: xor rdx, r9
    rdx = t14;

    // 0x14069847f: imul rdx, rdi
    rdx = t15;

    // 0x140698483: mov rdi, rbx
    rdi = v2848;

    // 0x1406984aa: mov r15, r9
    r15 = v4673;

    // 0x1406984ad: xor rsi, rdx
    rsi = t16;

    // 0x1406984bd: sete r14b
    r14 = t17;

    // 0x1406984cf: mov r9, r10
    r9 = v4514;

    // 0x1406984d2: xor r9, rsi
    r9 = t18;

    // 0x1406984d5: imul r9, rsi
    r9 = t19;

    // 0x1406984d9: mov rcx, r9
    rcx = v4713;

    // 0x1406984dc: shr rcx, 0x3c
    rcx = t20;

    // 0x1406984e0: mov r11, r9
    r11 = v4713;

    // 0x1406984e3: shr r11, 0x20
    r11 = t21;

    // 0x1406984e7: shr r11, cl
    r11 = t22;

    // 0x1406984ea: xor r11, r9
    r11 = t23;

    // 0x1406984ed: imul r11, rsi
    r11 = t24;

    // 0x1406984f1: xor r11, rdx
    r11 = t25;

    // 0x140698501: sete r13b
    r13 = t26;

    // 0x140698513: mov r9, r10
    r9 = v4514;

    // 0x140698516: xor r9, rsi
    r9 = t27;

    // 0x140698519: imul r9, rsi
    r9 = t28;

    // 0x14069851d: mov rcx, r9
    rcx = v4787;

    // 0x140698520: shr rcx, 0x3c
    rcx = t29;

    // 0x140698524: mov r11, r9
    r11 = v4787;

    // 0x140698527: shr r11, 0x20
    r11 = t30;

    // 0x14069852b: shr r11, cl
    r11 = t31;

    // 0x14069852e: xor r11, r9
    r11 = t32;

    // 0x140698531: imul r11, rsi
    r11 = t33;

    // 0x140698535: xor r11, rdx
    r11 = t34;

    // 0x140698545: sete bl
    rbx = t35;

    // 0x140698555: mov rax, r10
    rax = v4514;

    // 0x140698558: xor rax, rsi
    rax = t36;

    // 0x14069855b: imul rax, rsi
    rax = t37;

    // 0x14069855f: mov rcx, rax
    rcx = v4861;

    // 0x140698562: shr rcx, 0x3c
    rcx = t38;

    // 0x140698566: mov r11, rax
    r11 = v4861;

    // 0x140698569: shr r11, 0x20
    r11 = t39;

    // 0x14069856d: shr r11, cl
    r11 = t40;

    // 0x140698570: xor r11, rax
    r11 = t41;

    // 0x140698573: imul r11, rsi
    r11 = t42;

    // 0x140698577: xor r11, rdx
    r11 = t43;

    // 0x14069857a: sub r11, r8
    r11 = t44;

    // 0x14069857d: sub r11, r15
    r11 = v4908;

    // 0x14069858e: add r9, r11
    r9 = t45;

    // 0x140698591: mov eax, r13d
    rax = t46;

    // 0x140698594: and al, r14b
    rax = t47;

    // 0x140698597: and al, bl
    rax = t48;

    // 0x140698599: movzx eax, al
    rax = t49;

    // 0x1406985cb: mov rax, qword ptr [rbp - 0x40]
    rax = v3090;

    // 0x1406985cf: mov rsi, rax
    rsi = v5029;

    // 0x1406985d2: xor rsi, rdx
    rsi = v5027;

    // 0x1406985d9: mov rcx, rsi
    rcx = v5040;

    // 0x1406985e0: mov r11, rsi
    r11 = v5040;

    // 0x1406985f4: mov r14, rax
    r14 = v5029;

    // 0x1406985f7: mov r10, rax
    r10 = v5029;

    // 0x1406985fa: xor r14, rbx
    r14 = v5069;

    // 0x140698601: mov rcx, r14
    rcx = v5082;

    // 0x140698608: mov rax, r14
    rax = v5082;

    // 0x140698630: add rdx, r8
    rdx = v4558;

    // 0x140698666: mov rbx, r10
    rbx = v5073;

    // 0x140698669: xor rbx, r11
    rbx = v5202;

    // 0x140698670: mov rcx, rbx
    rcx = v5213;

    // 0x140698677: mov r14, rbx
    r14 = v5213;

    // 0x1406986aa: mov rbx, r10
    rbx = v5073;

    // 0x1406986ad: mov r12, r10
    r12 = v5073;

    // 0x1406986b0: xor rbx, r11
    rbx = v5276;

    // 0x1406986b7: mov rcx, rbx
    rcx = v5289;

    // 0x1406986be: mov r14, rbx
    r14 = v5289;

    // 0x1406986d2: mov r10, qword ptr [rbp - 0x20]
    r10 = v3484;

    // 0x1406986d6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3602;

    // 0x140698703: mov r11, r12
    r11 = v5280;

    // 0x140698706: xor r11, r10
    r11 = v5365;

    // 0x14069870d: mov rcx, r11
    rcx = v5376;

    // 0x140698714: mov rbx, r11
    rbx = v5376;

    // 0x14069872b: sub rbx, qword ptr [rbp - 0x78]
    rbx = v5423;

    // 0x14069872f: sub rbx, r9
    rbx = v5431;

    // 0x140698732: sub rbx, rsi
    rbx = v5439;

    // 0x140698746: add rdx, rsi
    rdx = v5465;

    // 0x14069876e: add rsi, rax
    rsi = v5483;

    // 0x140698775: mov r15, qword ptr [rbp - 0x50]
    r15 = v3144;

    // 0x140698779: mov eax, r15d
    rax = t50;

    // 0x14069877c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3103;

    // 0x140698783: and eax, r12d
    rax = t51;

    // 0x140698786: add eax, eax
    rax = t52;

    // 0x140698788: lea r11d, [r15 + r12]
    r11 = t53;

    // 0x14069878c: mov esi, r11d
    rsi = t53;

    // 0x14069878f: sub r11d, eax
    r11 = t54;

    // 0x140698792: mov rcx, r15
    rcx = v5550;

    // 0x140698795: shr rcx, 0x18
    rcx = t55;

    // 0x140698799: mov rdx, r12
    rdx = v5555;

    // 0x14069879c: shr rdx, 0x18
    rdx = t56;

    // 0x1406987a0: and ecx, edx
    rcx = t57;

    // 0x1406987a7: mov ebx, r15d
    rbx = t58;

    // 0x1406987aa: and ebx, edx
    rbx = t59;

    // 0x1406987ac: and esi, edx
    rsi = t60;

    // 0x1406987ae: and r11d, edx
    r11 = t61;

    // 0x1406987b1: mov rdi, r12
    rdi = v5555;

    // 0x1406987b4: shr rdi, 0x19
    rdi = t62;

    // 0x1406987b8: mov r9, r15
    r9 = v5550;

    // 0x1406987bb: shr r9, 0x19
    r9 = t63;

    // 0x1406987bf: mov r14d, r9d
    r14 = t64;

    // 0x1406987c2: and r14d, edx
    r14 = t65;

    // 0x1406987c5: add r9d, edi
    r9 = t66;

    // 0x1406987cd: seta r8b
    r8 = t67;

    // 0x1406987d6: seta bl
    rbx = t68;

    // 0x1406987d9: add r9d, r8d
    r9 = t69;

    // 0x1406987dc: mov r10d, r9d
    r10 = t69;

    // 0x1406987df: and r10d, edx
    r10 = t70;

    // 0x1406987e2: sub r9d, ecx
    r9 = t71;

    // 0x1406987e5: sub r9d, ebx
    r9 = t72;

    // 0x1406987e8: and edx, r9d
    rdx = t73;

    // 0x1406987eb: shl r9, 0x19
    r9 = t74;

    // 0x1406987ef: or r11, r9
    r11 = t75;

    // 0x1406987f2: mov rsi, r15
    rsi = v5550;

    // 0x1406987f5: shr rsi, 0x31
    rsi = t76;

    // 0x1406987f9: mov r9, r12
    r9 = v5555;

    // 0x1406987fc: shr r9, 0x31
    r9 = t77;

    // 0x140698800: and esi, r9d
    rsi = t78;

    // 0x140698803: shr r15, 0x32
    r15 = t79;

    // 0x140698807: mov r9, r12
    r9 = v5555;

    // 0x14069880a: shr r9, 0x32
    r9 = t80;

    // 0x140698813: seta al
    rax = t81;

    // 0x140698816: add edi, r8d
    rdi = t82;

    // 0x140698822: sete r14b
    r14 = t83;

    // 0x140698826: and r14d, r8d
    r14 = t84;

    // 0x140698829: or r14d, eax
    r14 = t85;

    // 0x140698831: seta al
    rax = t86;

    // 0x140698834: add ecx, ebx
    rcx = t87;

    // 0x140698836: neg ecx
    rcx = t88;

    // 0x140698840: sete dl
    rdx = t89;

    // 0x140698843: and edx, ebx
    rdx = t90;

    // 0x140698845: or edx, eax
    rdx = t91;

    // 0x140698847: add edx, esi
    rdx = t92;

    // 0x140698849: add r9d, r15d
    r9 = t93;

    // 0x14069884c: add r9d, r14d
    r9 = t94;

    // 0x14069884f: sub r9d, edx
    r9 = t95;

    // 0x14069885c: and rdi, r11
    rdi = t96;

    // 0x14069885f: shl r9, 0x32
    r9 = t97;

    // 0x140698863: or rdi, r9
    rdi = t98;

    // 0x140698866: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2805;

    // 0x14069886a: sub rcx, rdi
    rcx = t99;

    // 0x14069886d: mov rax, rcx
    rax = v6002;

    // 0x140698875: sub r12, rdi
    r12 = t100;

    // 0x140698878: sub r12, rax
    r12 = v6016;

    // 0x14069887b: sub rcx, rax
    rcx = v6002;

    // 0x14069887e: add rax, rdi
    rax = v5993;

    // 0x140698881: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4167;

    // 0x140698888: imul r12, rbx
    r12 = v6024;

    // 0x14069888c: add rax, r12
    rax = t101;

    // 0x14069888f: sub rcx, r12
    rcx = t102;

    // 0x140698892: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4660;

    // 0x140698896: or rsi, qword ptr [rbp - 0x48]
    rsi = v5142;

    // 0x14069889a: mov r10, qword ptr [rbp - 0x28]
    r10 = v4966;

    // 0x14069889e: or r10, qword ptr [rbp - 0x18]
    r10 = v5509;

    // 0x1406988a2: mov rdx, r10
    rdx = v6081;

    // 0x1406988a5: or rdx, rsi
    rdx = v6072;

    // 0x1406988a8: mov r9, qword ptr [rbp - 0x90]
    r9 = v4494;

    // 0x1406988af: or rdx, r9
    rdx = v6097;

    // 0x1406988ba: add rcx, rax
    rcx = v6054;

    // 0x1406988bd: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1406988c4: mov rax, qword ptr [rbp - 0x20]
    rax = v5531;

    // 0x1406988e2: mov dl, byte ptr [rbp - 3]
    rdx = t35;

    // 0x1406988e5: and dl, byte ptr [rbp - 4]
    rdx = t103;

    // 0x1406988e8: and dl, byte ptr [rbp - 5]
    rdx = t104;

    // 0x1406988eb: mov r8, qword ptr [rbp - 0x88]
    r8 = v2848;

    // 0x1406988f5: movzx edx, dl
    rdx = t105;

    // 0x1406988fb: mov r8, qword ptr [rbp - 0x98]
    r8 = v2867;

    // 0x140698908: mov r15, qword ptr [rbp - 0x80]
    r15 = v3398;

    // 0x14069891f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4282;

    // 0x140698936: imul r8, r14
    r8 = v6286;

    // 0x140698944: mov rax, r14
    rax = v6279;

    // 0x140698947: mul rcx
    rax = v6292;

    // 0x14069894a: mov rcx, rax
    rcx = v6296;

    // 0x14069894d: add rdx, r8
    rdx = v6288;

    // 0x14069896a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2973;

    // 0x140698975: mov rax, rcx
    rax = v6313;

    // 0x14069897b: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2960;

    // 0x140698986: add rdx, r11
    rdx = v6346;

    // 0x140698989: add rdx, r8
    rdx = v6333;

    // 0x140698996: mov rax, r15
    rax = v6229;

    // 0x1406989a1: or rax, qword ptr [rbp - 0x100]
    rax = v2886;

    // 0x1406989a8: mov r15, qword ptr [rbp - 0x40]
    r15 = v3090;

    // 0x1406989af: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2986;

    // 0x1406989b6: sub rdx, rcx
    rdx = v6412;

    // 0x1406989b9: or rax, rsi
    rax = v6072;

    // 0x1406989bc: or rax, r10
    rax = v6081;

    // 0x1406989bf: or rax, r9
    rax = v6097;

    // 0x1406989c6: add rax, rcx
    rax = v6410;

    // 0x1406989ce: mov rax, qword ptr [rbp - 0xc8]
    rax = v3787;

    // 0x1406989dc: or rsi, rbx
    rsi = v6048;

    // 0x1406989df: or rax, r10
    rax = v6468;

    // 0x1406989e2: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3994;

    // 0x1406989ef: or rcx, r9
    rcx = v6498;

    // 0x1406989f2: mov r11, r9
    r11 = v6097;

    // 0x1406989ff: imul rax, rcx
    rax = v6514;

    // 0x140698a10: imul rcx, qword ptr [rbp - 0x108]
    rcx = v2999;

    // 0x140698a22: imul r8, r14
    r8 = v6534;

    // 0x140698a30: mov rax, r14
    rax = v6279;

    // 0x140698a33: mul rdx
    rax = v6540;

    // 0x140698a36: add rdx, r8
    rdx = v6536;

    // 0x140698a58: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3025;

    // 0x140698a63: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3012;

    // 0x140698a71: add rdx, rcx
    rdx = v6596;

    // 0x140698a74: add rdx, r8
    rdx = v6590;

    // 0x140698a8b: imul rcx, r14
    rcx = v6643;

    // 0x140698a99: mov rax, r14
    rax = v6279;

    // 0x140698a9c: mul rdx
    rax = v6649;

    // 0x140698a9f: add rdx, rcx
    rdx = v6645;

    // 0x140698abc: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3051;

    // 0x140698ac7: mov r8, qword ptr [rbp - 0x130]
    r8 = v3038;

    // 0x140698ad5: add rdx, r8
    rdx = v6694;

    // 0x140698ad8: add rdx, rcx
    rdx = v6688;

    // 0x140698ae8: or rsi, r10
    rsi = v6475;

    // 0x140698af9: or rsi, r9
    rsi = v6741;

    // 0x140698b00: add rax, qword ptr [rbp - 0xe0]
    rax = v3554;

    // 0x140698b19: imul rcx, r14
    rcx = v6784;

    // 0x140698b27: mov rax, r14
    rax = v6279;

    // 0x140698b2a: mul rdx
    rax = v6790;

    // 0x140698b2d: add rdx, rcx
    rdx = v6786;

    // 0x140698b4a: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3129;

    // 0x140698b55: mov r8, qword ptr [rbp - 0x148]
    r8 = v3116;

    // 0x140698b63: add rdx, r8
    rdx = v6835;

    // 0x140698b66: add rdx, rcx
    rdx = v6829;

    // 0x140698b79: mov r8, qword ptr [rbp - 0x68]
    r8 = v4053;

    // 0x140698b7d: or rsi, r8
    rsi = v6754;

    // 0x140698b80: mov rax, qword ptr [rbp - 0x50]
    rax = v3144;

    // 0x140698b84: sub rax, rdi
    rax = t106;

    // 0x140698b87: imul rax, rsi
    rax = v6893;

    // 0x140698b8b: add rax, rdi
    rax = t107;

    // 0x140698ba0: imul rsi, r14
    rsi = v6924;

    // 0x140698bae: mov rax, r14
    rax = v6279;

    // 0x140698bb1: mul rcx
    rax = v6930;

    // 0x140698bb4: mov rcx, rax
    rcx = v6934;

    // 0x140698bb7: add rdx, rsi
    rdx = v6926;

    // 0x140698bd4: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3170;

    // 0x140698bdf: mov rax, rcx
    rax = v6951;

    // 0x140698be5: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3157;

    // 0x140698bf0: add rdx, rdi
    rdx = v6984;

    // 0x140698bf3: add rdx, rsi
    rdx = v6971;

    // 0x140698c06: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3183;

    // 0x140698c0d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3383;

    // 0x140698c14: sub rdx, rcx
    rdx = v7026;

    // 0x140698c17: mov rax, rdx
    rax = v7030;

    // 0x140698c1e: mov rdi, r8
    rdi = v6882;

    // 0x140698c21: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3272;

    // 0x140698c25: sub rsi, rcx
    rsi = v7046;

    // 0x140698c28: add rcx, rax
    rcx = v7040;

    // 0x140698c2b: sub rsi, rax
    rsi = v7048;

    // 0x140698c2e: sub rdx, rax
    rdx = v7030;

    // 0x140698c35: add rcx, rsi
    rcx = v7080;

    // 0x140698c38: sub rdx, rsi
    rdx = v7072;

    // 0x140698c40: add rdx, rcx
    rdx = v7084;

    // 0x140698c55: imul rcx, r14
    rcx = v7123;

    // 0x140698c63: mov rax, r14
    rax = v6279;

    // 0x140698c66: mul rdx
    rax = v7129;

    // 0x140698c69: add rdx, rcx
    rdx = v7125;

    // 0x140698c86: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3209;

    // 0x140698c91: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3196;

    // 0x140698c9f: add rdx, rsi
    rdx = v7174;

    // 0x140698ca2: add rdx, rcx
    rdx = v7168;

    // 0x140698cb5: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3736;

    // 0x140698cbc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4446;

    // 0x140698cd7: add rax, rcx
    rax = v7221;

    // 0x140698ce7: mov r9, qword ptr [rbp - 0x58]
    r9 = v4660;

    // 0x140698cef: add rcx, rax
    rcx = v7247;

    // 0x140698d10: mov r10, qword ptr [rbp - 0x48]
    r10 = v5142;

    // 0x140698d18: add rdx, rax
    rdx = v7299;

    // 0x140698d49: add rcx, rdx
    rcx = v7344;

    // 0x140698d4c: imul rcx, rbx
    rcx = v7346;

    // 0x140698d64: sub rdx, rsi
    rdx = v7358;

    // 0x140698d78: sub rdx, rdi
    rdx = v7380;

    // 0x140698d8d: sub rdx, r8
    rdx = v7402;

    // 0x140698da1: sub rdx, r9
    rdx = v7424;

    // 0x140698db6: add rax, qword ptr [rbp - 0x178]
    rax = v3077;

    // 0x140698dc0: add rax, rsi
    rax = v7476;

    // 0x140698dc3: add rax, rdi
    rax = v7484;

    // 0x140698dc6: add rax, r8
    rax = v7492;

    // 0x140698dc9: add rax, r9
    rax = v7500;

    // 0x140698dcc: add rax, r10
    rax = v7508;

    // 0x140698de7: pop rbp
    rbp = v2057;

    // 0x1403a328d: mov rsp, r12
    rsp = v6129;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6121;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6447;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6530;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6765;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6905;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7104;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a329d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t115;
    *(uint8_t*)0x7fff001fee76 = t116;
    *(uint8_t*)0x7fff001fee75 = t117;
    *(uint8_t*)0x7fff001fee74 = t118;
    *(uint8_t*)0x7fff001fee73 = t119;
    *(uint8_t*)0x7fff001fee72 = t120;
    *(uint8_t*)0x7fff001fee71 = t121;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t122;
    *(uint8_t*)0x7fff001fee96 = t123;
    *(uint8_t*)0x7fff001fee95 = t124;
    *(uint8_t*)0x7fff001fee94 = t125;
    *(uint8_t*)0x7fff001fee93 = t126;
    *(uint8_t*)0x7fff001fee92 = t127;
    *(uint8_t*)0x7fff001fee91 = t128;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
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
    *(uint8_t*)0x7fff001feecf = t129;
    *(uint8_t*)0x7fff001feece = t130;
    *(uint8_t*)0x7fff001feecd = t131;
    *(uint8_t*)0x7fff001feecc = t132;
    *(uint8_t*)0x7fff001feecb = t133;
    *(uint8_t*)0x7fff001feeca = t134;
    *(uint8_t*)0x7fff001feec9 = t135;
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
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t136;
    *(uint8_t*)0x7fff001fee26 = t137;
    *(uint8_t*)0x7fff001fee25 = t138;
    *(uint8_t*)0x7fff001fee24 = t139;
    *(uint8_t*)0x7fff001fee23 = t140;
    *(uint8_t*)0x7fff001fee22 = t141;
    *(uint8_t*)0x7fff001fee21 = t142;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t143;
    *(uint8_t*)0x7fff001fef2e = t144;
    *(uint8_t*)0x7fff001fef2d = t145;
    *(uint8_t*)0x7fff001fef2c = t146;
    *(uint8_t*)0x7fff001fef2b = t147;
    *(uint8_t*)0x7fff001fef2a = t148;
    *(uint8_t*)0x7fff001fef29 = t149;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t150;
    *(uint8_t*)0x7fff001fef3e = t151;
    *(uint8_t*)0x7fff001fef3d = t152;
    *(uint8_t*)0x7fff001fef3c = t153;
    *(uint8_t*)0x7fff001fef3b = t154;
    *(uint8_t*)0x7fff001fef3a = t155;
    *(uint8_t*)0x7fff001fef39 = t156;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t157;
    *(uint8_t*)0x7fff001fef46 = t158;
    *(uint8_t*)0x7fff001fef45 = t159;
    *(uint8_t*)0x7fff001fef44 = t160;
    *(uint8_t*)0x7fff001fef43 = t161;
    *(uint8_t*)0x7fff001fef42 = t162;
    *(uint8_t*)0x7fff001fef41 = t163;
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
    *(uint8_t*)0x7fff001fef67 = t164;
    *(uint8_t*)0x7fff001fef66 = t165;
    *(uint8_t*)0x7fff001fef65 = t166;
    *(uint8_t*)0x7fff001fef64 = t167;
    *(uint8_t*)0x7fff001fef63 = t168;
    *(uint8_t*)0x7fff001fef62 = t169;
    *(uint8_t*)0x7fff001fef61 = t170;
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
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t171;
    *(uint8_t*)0x7fff001fef96 = t172;
    *(uint8_t*)0x7fff001fef95 = t173;
    *(uint8_t*)0x7fff001fef94 = t174;
    *(uint8_t*)0x7fff001fef93 = t175;
    *(uint8_t*)0x7fff001fef92 = t176;
    *(uint8_t*)0x7fff001fef91 = t177;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t178;
    *(uint8_t*)0x7fff001fef9e = t179;
    *(uint8_t*)0x7fff001fef9d = t180;
    *(uint8_t*)0x7fff001fef9c = t181;
    *(uint8_t*)0x7fff001fef9b = t182;
    *(uint8_t*)0x7fff001fef9a = t183;
    *(uint8_t*)0x7fff001fef99 = t184;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t185;
    *(uint8_t*)0x7fff001fefb6 = t186;
    *(uint8_t*)0x7fff001fefb5 = t187;
    *(uint8_t*)0x7fff001fefb4 = t188;
    *(uint8_t*)0x7fff001fefb3 = t189;
    *(uint8_t*)0x7fff001fefb2 = t190;
    *(uint8_t*)0x7fff001fefb1 = t191;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403c65af: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a2dba1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a2dbb2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140697e32: push rbp
    *(uint8_t*)0x7fff001fee37 = t164;
    *(uint8_t*)0x7fff001fee36 = t165;
    *(uint8_t*)0x7fff001fee35 = t166;
    *(uint8_t*)0x7fff001fee34 = t167;
    *(uint8_t*)0x7fff001fee33 = t168;
    *(uint8_t*)0x7fff001fee32 = t169;
    *(uint8_t*)0x7fff001fee31 = t170;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140697e41: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x5e;
    *(uint8_t*)0x7fff001fedc6 = 0x80;
    *(uint8_t*)0x7fff001fedc5 = 0x32;
    *(uint8_t*)0x7fff001fedc4 = 0x60;
    *(uint8_t*)0x7fff001fedc3 = 0x88;
    *(uint8_t*)0x7fff001fedc2 = 0xa9;
    *(uint8_t*)0x7fff001fedc1 = 0x73;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140697e4a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t192;
    *(uint8_t*)0x7fff001fee06 = t193;
    *(uint8_t*)0x7fff001fee05 = t194;
    *(uint8_t*)0x7fff001fee04 = t195;
    *(uint8_t*)0x7fff001fee03 = t196;
    *(uint8_t*)0x7fff001fee02 = t197;
    *(uint8_t*)0x7fff001fee01 = t198;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140697e77: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa8a187108e15747a;

    // 0x140697e8a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ec886b314378c60;

    // 0x140697e9d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ec886b314378c5f;

    // 0x140697ea7: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2886;

    // 0x140697ee0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2960;

    // 0x140697eec: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2973;

    // 0x140697ef8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t199;
    *(uint8_t*)0x7fff001fed3e = t200;
    *(uint8_t*)0x7fff001fed3d = t201;
    *(uint8_t*)0x7fff001fed3c = t202;
    *(uint8_t*)0x7fff001fed3b = t203;
    *(uint8_t*)0x7fff001fed3a = t204;
    *(uint8_t*)0x7fff001fed39 = t205;
    *(uint64_t*)0x7fff001fed38 = v2986;

    // 0x140697f04: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2999;

    // 0x140697f10: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3012;

    // 0x140697f1c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3025;

    // 0x140697f2b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3038;

    // 0x140697f37: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3051;

    // 0x140697f46: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t206;
    *(uint8_t*)0x7fff001fee0e = t207;
    *(uint8_t*)0x7fff001fee0d = t208;
    *(uint8_t*)0x7fff001fee0c = t209;
    *(uint8_t*)0x7fff001fee0b = t210;
    *(uint8_t*)0x7fff001fee0a = t211;
    *(uint8_t*)0x7fff001fee09 = t212;
    *(uint64_t*)0x7fff001fee08 = v3064;

    // 0x140697f52: mov qword ptr [rbp - 0x178], r15
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v3077;

    // 0x140697f61: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x140697f70: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t213;
    *(uint8_t*)0x7fff001fed86 = t214;
    *(uint8_t*)0x7fff001fed85 = t215;
    *(uint8_t*)0x7fff001fed84 = t216;
    *(uint8_t*)0x7fff001fed83 = t217;
    *(uint8_t*)0x7fff001fed82 = t218;
    *(uint8_t*)0x7fff001fed81 = t219;
    *(uint64_t*)0x7fff001fed80 = v3103;

    // 0x140697f7f: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3116;

    // 0x140697f8e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3129;

    // 0x140697fa5: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t220;
    *(uint8_t*)0x7fff001fede6 = t221;
    *(uint8_t*)0x7fff001fede5 = t222;
    *(uint8_t*)0x7fff001fede4 = t223;
    *(uint8_t*)0x7fff001fede3 = t224;
    *(uint8_t*)0x7fff001fede2 = t225;
    *(uint8_t*)0x7fff001fede1 = t226;
    *(uint64_t*)0x7fff001fede0 = v3144;

    // 0x140697fb1: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3157;

    // 0x140697fc0: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3170;

    // 0x140697fcf: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t227;
    *(uint8_t*)0x7fff001fecd6 = t228;
    *(uint8_t*)0x7fff001fecd5 = t229;
    *(uint8_t*)0x7fff001fecd4 = t230;
    *(uint8_t*)0x7fff001fecd3 = t231;
    *(uint8_t*)0x7fff001fecd2 = t232;
    *(uint8_t*)0x7fff001fecd1 = t233;
    *(uint64_t*)0x7fff001fecd0 = v3183;

    // 0x140697fde: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3196;

    // 0x140697fed: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3209;

    // 0x14069800c: mov dword ptr [r10 + rdx], ecx
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x140698013: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3090;

    // 0x140698022: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3272;

    // 0x140698085: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3383;

    // 0x1406980dd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3484;

    // 0x14069814e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3602;

    // 0x1406981b7: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = 0xf5;
    *(uint8_t*)0x7fff001fed16 = 0x93;
    *(uint8_t*)0x7fff001fed15 = 0x84;
    *(uint8_t*)0x7fff001fed14 = 0x76;
    *(uint8_t*)0x7fff001fed13 = 0x30;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xaa;
    *(uint64_t*)0x7fff001fed10 = v3736;

    // 0x1406981e0: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3787;

    // 0x1406981f1: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3554;

    // 0x140698230: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3885;

    // 0x14069827a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x32fc4304ff7988d5;

    // 0x140698280: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3994;

    // 0x1406982b8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4053;

    // 0x1406982f3: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2867;

    // 0x140698310: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4167;

    // 0x140698328: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x44a5c6d4b13789b4;

    // 0x14069832f: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14069836e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4fc4f68d86aa4052;

    // 0x140698374: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4282;

    // 0x1406983be: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4413f6f267b8c5c1;

    // 0x1406983c7: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x1406983f6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x60;
    *(uint8_t*)0x7fff001fed5e = 0xa7;
    *(uint8_t*)0x7fff001fed5d = 0xee;
    *(uint8_t*)0x7fff001fed5c = 0xae;
    *(uint8_t*)0x7fff001fed5b = 0x9e;
    *(uint8_t*)0x7fff001fed5a = 0xe5;
    *(uint8_t*)0x7fff001fed59 = 0x6d;
    *(uint64_t*)0x7fff001fed58 = v4446;

    // 0x140698419: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4494;

    // 0x140698486: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2848;

    // 0x1406984a2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4660;

    // 0x1406984ba: cmp rsi, rcx
    *(bytes<0>*)<sym> = t234;

    // 0x1406984c1: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t235;
    *(uint8_t*)0x7fff001fee2c = t235;

    // 0x1406984fe: cmp r11, rcx
    *(bytes<0>*)<sym> = t236;

    // 0x140698505: mov byte ptr [rbp - 5], r13b
    *(uint8_t*)0x7fff001fee2b = t237;
    *(uint8_t*)0x7fff001fee2b = t237;

    // 0x140698542: cmp r11, rcx
    *(bytes<0>*)<sym> = t238;

    // 0x140698548: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t239;
    *(uint8_t*)0x7fff001fee2d = t239;

    // 0x140698580: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4677;

    // 0x140698591: mov eax, r13d
    *(bytes<0>*)<sym> = t240;

    // 0x140698599: movzx eax, al
    *(bytes<0>*)<sym> = t241;
    *(bytes<0>*)<sym> = t242;

    // 0x14069859e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4966;

    // 0x1406985b2: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa1c791807957cbc8;

    // 0x1406985b5: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x8d;
    *(uint8_t*)0x7fff001fedb6 = 0xe4;
    *(uint8_t*)0x7fff001fedb5 = 0x82;
    *(uint8_t*)0x7fff001fedb4 = 0xac;
    *(uint8_t*)0x7fff001fedb3 = 0xa6;
    *(uint8_t*)0x7fff001fedb2 = 0x40;
    *(uint8_t*)0x7fff001fedb1 = 0x66;
    *(uint64_t*)0x7fff001fedb0 = v3398;

    // 0x1406985be: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x140698628: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5142;

    // 0x140698651: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x209b18867e64b811;

    // 0x140698658: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140698695: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6eb1073fbd3f72d9;

    // 0x14069869c: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1406986da: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5322;

    // 0x1406986f2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd66e164cb5fad0e7;

    // 0x140698766: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5509;

    // 0x140698771: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x71;
    *(uint8_t*)0x7fff001fee16 = 0xe2;
    *(uint8_t*)0x7fff001fee15 = 0x9c;
    *(uint8_t*)0x7fff001fee14 = 0xb0;
    *(uint8_t*)0x7fff001fee13 = 0xee;
    *(uint8_t*)0x7fff001fee12 = 0xf3;
    *(uint8_t*)0x7fff001fee11 = 0x26;
    *(uint64_t*)0x7fff001fee10 = v5531;

    // 0x140698779: mov eax, r15d
    *(bytes<0>*)<sym> = t243;

    // 0x140698783: and eax, r12d
    *(bytes<0>*)<sym> = t244;

    // 0x140698786: add eax, eax
    *(bytes<0>*)<sym> = t245;

    // 0x140698788: lea r11d, [r15 + r12]
    *(bytes<0>*)<sym> = t246;

    // 0x14069878f: sub r11d, eax
    *(bytes<0>*)<sym> = t247;

    // 0x1406987a0: and ecx, edx
    *(bytes<0>*)<sym> = t248;

    // 0x1406987a7: mov ebx, r15d
    *(bytes<0>*)<sym> = t243;

    // 0x1406987aa: and ebx, edx
    *(bytes<0>*)<sym> = t249;

    // 0x1406987ac: and esi, edx
    *(bytes<0>*)<sym> = t250;

    // 0x1406987ae: and r11d, edx
    *(bytes<0>*)<sym> = t251;

    // 0x1406987bf: mov r14d, r9d
    *(bytes<0>*)<sym> = t252;

    // 0x1406987c2: and r14d, edx
    *(bytes<0>*)<sym> = t253;

    // 0x1406987c5: add r9d, edi
    *(bytes<0>*)<sym> = t254;

    // 0x1406987cb: cmp ebx, esi
    *(bytes<0>*)<sym> = t255;

    // 0x1406987d3: cmp r11d, esi
    *(bytes<0>*)<sym> = t256;

    // 0x1406987d9: add r9d, r8d
    *(bytes<0>*)<sym> = t257;

    // 0x1406987df: and r10d, edx
    *(bytes<0>*)<sym> = t258;

    // 0x1406987e2: sub r9d, ecx
    *(bytes<0>*)<sym> = t259;

    // 0x1406987e5: sub r9d, ebx
    *(bytes<0>*)<sym> = t260;

    // 0x1406987e8: and edx, r9d
    *(bytes<0>*)<sym> = t261;

    // 0x140698800: and esi, r9d
    *(bytes<0>*)<sym> = t262;

    // 0x140698810: cmp r14d, r10d
    *(bytes<0>*)<sym> = t263;

    // 0x140698816: add edi, r8d
    *(bytes<0>*)<sym> = t264;

    // 0x14069881c: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = t265;

    // 0x140698826: and r14d, r8d
    *(bytes<0>*)<sym> = t266;

    // 0x140698829: or r14d, eax
    *(bytes<0>*)<sym> = t267;

    // 0x14069882e: cmp edx, r10d
    *(bytes<0>*)<sym> = t268;

    // 0x140698834: add ecx, ebx
    *(bytes<0>*)<sym> = t269;

    // 0x140698836: neg ecx
    *(bytes<0>*)<sym> = t270;

    // 0x14069883a: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t271;

    // 0x140698843: and edx, ebx
    *(bytes<0>*)<sym> = t272;

    // 0x140698845: or edx, eax
    *(bytes<0>*)<sym> = t273;

    // 0x140698847: add edx, esi
    *(bytes<0>*)<sym> = t274;

    // 0x140698849: add r9d, r15d
    *(bytes<0>*)<sym> = t275;

    // 0x14069884c: add r9d, r14d
    *(bytes<0>*)<sym> = t276;

    // 0x14069884f: sub r9d, edx
    *(bytes<0>*)<sym> = t277;

    // 0x1406988b2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6099;

    // 0x1406988c8: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x71;
    *(uint8_t*)0x7fff001fee46 = 0xe2;
    *(uint8_t*)0x7fff001fee45 = 0x9c;
    *(uint8_t*)0x7fff001fee44 = 0xb0;
    *(uint8_t*)0x7fff001fee43 = 0xee;
    *(uint8_t*)0x7fff001fee42 = 0xf3;
    *(uint8_t*)0x7fff001fee41 = 0x26;
    *(uint64_t*)0x7fff001fee40 = v6131;

    // 0x1406988cc: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
    *(uint64_t*)0x7fff001fee48 = v6121;

    // 0x1406988f5: movzx edx, dl
    *(bytes<0>*)<sym> = t285;
    *(bytes<0>*)<sym> = t286;

    // 0x14069898c: mov qword ptr [r12 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6339;

    // 0x140698991: mov qword ptr [r12 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v6358;

    // 0x1406989c9: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6447;

    // 0x140698a53: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6530;

    // 0x140698a77: mov qword ptr [r12 + 0x58], rax
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v6600;

    // 0x140698a7c: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6613;

    // 0x140698adb: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v6698;

    // 0x140698ae0: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6711;

    // 0x140698b07: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6765;

    // 0x140698b69: mov qword ptr [r12 + 0x130], rax
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v6839;

    // 0x140698b71: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v6852;

    // 0x140698b8e: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
    *(uint64_t*)0x7fff001fef98 = v6905;

    // 0x140698bf6: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6977;

    // 0x140698bfe: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6996;

    // 0x140698c43: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7104;

    // 0x140698ca5: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7178;

    // 0x140698cad: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7191;

    // 0x140698d1b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf4;
    *(uint8_t*)0x7fff001fefde = 0x88;
    *(uint8_t*)0x7fff001fefdd = 0xdd;
    *(uint8_t*)0x7fff001fefdc = 0x2;
    *(uint8_t*)0x7fff001fefdb = 0xa4;
    *(uint8_t*)0x7fff001fefda = 0x9e;
    *(uint8_t*)0x7fff001fefd9 = 0xf8;
    *(uint64_t*)0x7fff001fefd8 = v7313;

    // 0x1403a3290: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1403a3295;

    // 0x1403a329d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1403a32a1;

    // 0x1762: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
