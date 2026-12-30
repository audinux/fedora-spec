# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ESTELA.webp

Name: fm1-ESTELA
Version: 1.1.1
Release: 1%{?dist}
Summary: Generative space ambient: the FM-1 writes and plays endless songs by itself, with verses, choruses and a returning theme, over strings, a singing lead, arpeggios, bass, a rhythm box and cosmic sounds. Play along on the keys, or play the melody yourself. Every song can be saved from its seed.
License: MPL-2.0
URL: https://github.com/carloslpf/estela
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/estela-1.1.1.fwsc

%description
Generative space ambient: the FM-1 writes and plays endless songs by itself, with verses, choruses and a returning theme, over strings, a singing lead, arpeggios, bass, a rhythm box and cosmic sounds. Play along on the keys, or play the melody yourself. Every song can be saved from its seed.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.1-1
- update to Wed Dec 30 2026-1