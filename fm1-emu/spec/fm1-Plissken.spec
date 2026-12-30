# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Plissken.webp

Name: fm1-Plissken
Version: 0.32
Release: 1%{?dist}
Summary: A seven-part FM-1 soundtrack sketch: play Juno-style synth, piano, Pro One-style synth, guitar, bass and LM-1 drums, with CS-50 and CS-80-inspired sounds, chord modes and phrase recording.
License: MPL-2.0
URL: https://github.com/dustekin/plissken
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/plissken-0.32.fwsc

%description
A seven-part FM-1 soundtrack sketch: play Juno-style synth, piano, Pro One-style synth, guitar, bass and LM-1 drums, with CS-50 and CS-80-inspired sounds, chord modes and phrase recording.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.32-1
- update to Wed Dec 30 2026-1