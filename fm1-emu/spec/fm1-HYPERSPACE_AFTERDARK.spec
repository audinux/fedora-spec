# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-HYPERSPACE_AFTERDARK.webp

Name: fm1-HYPERSPACE_AFTERDARK
Version: 0.1.0
Release: 1%{?dist}
Summary: Turn your FM-1 into a six-track groovebox. Sequence drums, bass and chords, play 128 presets and hold keys to punch in 32 live effects. Watch all six tracks drive a 3D light show. Experimental build.
License: MIT
URL: https://github.com/jphrased/hyperspace-afterdark
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hyperspaceafterdark-0.1.0.fwsc

%description
Turn your FM-1 into a six-track groovebox. Sequence drums, bass and chords, play 128 presets and hold keys to punch in 32 live effects. Watch all six tracks drive a 3D light show. Experimental build.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.0-1
- update to Wed Dec 30 2026-1