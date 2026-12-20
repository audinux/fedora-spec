# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-Camel_Groove.webp

Name: fm1-Camel_Groove
Version: 0.2.64
Release: 1.beta%{?dist}
Summary: Techno meets rebetiko: five-part FM-1 groovebox (808, 303 acid, bass, VA/FM/plucked strings, SYNTH 3) generating TECHNO, techno-rebetiko and BREAKBEAT tracks — zeibekiko 9/8 in Hijaz, clean synthesized bouzouki/baglamas/tzouras with kompania, distinct Piraeus/Smyrna/Zeibekiko Dub/Hasapiko worlds…
License: GPL-3.0
URL: https://github.com/JiannisCamel/camel-groove
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/camelgroove-0.2.64-beta.fwsc

%description
Techno meets rebetiko: five-part FM-1 groovebox (808, 303 acid, bass, VA/FM/plucked strings, SYNTH 3) generating TECHNO, techno-rebetiko and BREAKBEAT tracks — zeibekiko 9/8 in Hijaz, clean synthesized bouzouki/baglamas/tzouras with kompania, distinct Piraeus/Smyrna/Zeibekiko Dub/Hasapiko worlds…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 0.2.64-1.beta
- update to Sun Dec 20 2026-1